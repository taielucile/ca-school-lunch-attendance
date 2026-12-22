# Irvine grade-mixing regression; base R only.
# Run: Rscript analyze.R [folder containing daily_grade_lunch.csv] [output folder]
args <- commandArgs(trailingOnly=TRUE)
input <- if (length(args)>0) args[1] else "."
out <- if (length(args)>1) args[2] else file.path(input,"r_results")
dir.create(out,recursive=TRUE,showWarnings=FALSE)
d <- read.csv(file.path(input,"daily_grade_lunch.csv"),stringsAsFactors=FALSE)
d$reported <- tolower(as.character(d$reported))=="true"
stopifnot(!anyDuplicated(d[c("school","grade","day")]),all(d$attendance>=0),
          all(d$quantity_if_omissions_zero>=0))
schools <- sort(unique(d$school))
g <- data.frame(school=schools)
for (grade in c("PK","K","G1")) {
  v <- d[d$grade==grade,]
  a <- aggregate(cbind(attendance,quantity_if_omissions_zero,reported)~school,v,sum)
  i <- match(schools,a$school)
  for (item in c("attendance","quantity_if_omissions_zero","reported")) {
    z <- a[[item]][i]; z[is.na(z)] <- 0
    suffix <- switch(item,attendance="student_days",quantity_if_omissions_zero="lunches",reported="reported_days")
    g[[paste0(grade,"_",suffix)]] <- z
  }
  g[[paste0(grade,"_ADA")]] <- g[[paste0(grade,"_student_days")]]/5
  g[[paste0(grade,"_daily_lunches")]] <- g[[paste0(grade,"_lunches")]]/5
}
g$PK_K_ADA <- g$PK_ADA+g$K_ADA
g$PK_K_daily_lunches <- g$PK_daily_lunches+g$K_daily_lunches
g$total_ADA <- g$PK_K_ADA+g$G1_ADA
g$total_daily_lunches <- g$PK_K_daily_lunches+g$G1_daily_lunches
g$G1_share <- g$G1_ADA/g$total_ADA
g$lunches_per_attendance_day <- g$total_daily_lunches/g$total_ADA
g$actual_PK_K_rate <- g$PK_K_daily_lunches/g$PK_K_ADA
g$actual_G1_rate <- g$G1_daily_lunches/g$G1_ADA
g$K_G1_ADA <- g$K_ADA+g$G1_ADA
g$K_G1_lunches <- g$K_daily_lunches+g$G1_daily_lunches
g$K_G1_share <- g$G1_ADA/g$K_G1_ADA
g$K_G1_rate <- g$K_G1_lunches/g$K_G1_ADA
stopifnot(nrow(g)==29,all(g$actual_G1_rate>g$actual_PK_K_rate))
hc3 <- function(fit) {
  X <- model.matrix(fit); A <- solve(crossprod(X))
  A %*% crossprod(X, X*(residuals(fit)/(1-hatvalues(fit)))^2) %*% A
}
contrast <- function(fit,c,label,model) {
  est <- as.numeric(crossprod(c,coef(fit)))
  se <- sqrt(as.numeric(t(c)%*%hc3(fit)%*%c))
  sec <- sqrt(as.numeric(t(c)%*%vcov(fit)%*%c))
  df <- df.residual(fit); t <- qt(.975,df)
  data.frame(model=model,term=label,n=nobs(fit),estimate=est,HC3_SE=se,
    HC3_CI_low=est-t*se,HC3_CI_high=est+t*se,HC3_p=2*pt(-abs(est/se),df),
    conventional_SE=sec,conventional_p=2*pt(-abs(est/sec),df),R2=summary(fit)$r.squared)
}
models <- function(z,label,young="PK_K_ADA",y="total_daily_lunches",
                   sx="G1_share",sy="lunches_per_attendance_day") {
  f <- lm(reformulate(c(young,"G1_ADA"),y),data=z)
  s <- lm(reformulate(sx,sy),data=z)
  rn <- paste0(label," / daily lunches")
  rbind(contrast(f,c(1,0,0),"intercept",rn),
        contrast(f,c(0,1,0),young,rn),
        contrast(f,c(0,0,1),"G1_ADA",rn),
        contrast(f,c(0,-1,1),"G1 minus younger",rn),
        contrast(s,c(0,1),"G1 share slope",paste0(label," / ratio scatter")))
}
reg <- rbind(models(g,"All 29 in-person schools"),
             models(subset(g,PK_ADA==0|PK_reported_days==5),"Complete PK lunch rows (or no PK attendance)"),
             models(subset(g,PK_reported_days==5),"Complete PK lunch rows only"),
             models(g,"K and 1st only","K_ADA","K_G1_lunches","K_G1_share","K_G1_rate"))
write.csv(reg,file.path(out,"regressions.csv"),row.names=FALSE)
loo <- do.call(rbind,lapply(seq_len(nrow(g)),function(i) {
  r <- models(g[-i,],"leave one site out")
  data.frame(omitted_school=g$school[i],G1_minus_younger=r$estimate[4],contrast_p=r$HC3_p[4],
             scatter_slope=r$estimate[5],slope_p=r$HC3_p[5])
}))
write.csv(loo,file.path(out,"leave_one_out.csv"),row.names=FALSE)
rates <- do.call(rbind,lapply(c("PK","K","G1","PK+K"),function(label){
  grade <- strsplit(label,"+",fixed=TRUE)[[1]]
  z <- d[d$grade %in% grade,]
  data.frame(grades=label,student_days=sum(z$attendance),recorded_lunches=sum(z$quantity_if_omissions_zero),
    rate_if_omissions_zero=sum(z$quantity_if_omissions_zero)/sum(z$attendance),
    missing_lunch_rows=sum(!z$reported),rate_on_reported_rows=sum(z$quantity,na.rm=TRUE)/sum(z$attendance[z$reported]))
}))
write.csv(rates,file.path(out,"observed_grade_rates.csv"),row.names=FALSE)
write.csv(g,file.path(out,"school_pilot.csv"),row.names=FALSE)
s <- lm(lunches_per_attendance_day~G1_share,data=g)
x <- seq(min(g$G1_share),max(g$G1_share),length.out=150)
X <- cbind(1,x); yh <- drop(X%*%coef(s)); se <- sqrt(rowSums((X%*%hc3(s))*X))
ci <- qt(.975,df.residual(s))*se
png(file.path(out,"irvine_scatter.png"),width=1440,height=1100,res=180)
par(mar=c(7.2,4.8,3,1.2))
plot(100*g$G1_share,100*g$lunches_per_attendance_day,xlab="First-grade share of PK + K + first-grade attendance (%)",
     ylab="Recorded lunches per 100 attended student-days",main="Irvine grade-mixing pilot | Nov. 3–7, 2025",
     pch=19,col="#1b6477",las=1,ylim=range(100*c(g$lunches_per_attendance_day,yh-ci,yh+ci)))
polygon(100*c(x,rev(x)),100*c(yh-ci,rev(yh+ci)),border=NA,col=adjustcolor("#a95020",alpha.f=.16))
lines(100*x,100*yh,col="#a95020",lwd=2)
points(100*g$G1_share,100*g$lunches_per_attendance_day,pch=19,col="#1b6477")
legend("topright",legend=c("School-level OLS fit","95% HC3 confidence band"),lty=c(1,NA),lwd=c(2,NA),pch=c(NA,15),col=c("#a95020",adjustcolor("#a95020",alpha.f=.35)),bty="n",cex=.8)
mtext("29 in-person schools; PK is the district report label.",side=1,line=4,cex=.8)
mtext("Missing PK lunch rows treated as zero recorded lunches.",side=1,line=5,cex=.8)
dev.off()
# Cross-language check against archived Python results when available.
refpath <- file.path(input,"regressions.csv")
if (file.exists(refpath)) {
  ref <- read.csv(refpath,stringsAsFactors=FALSE)
  stopifnot(identical(ref$model,reg$model),identical(ref$term,reg$term))
  cols <- c("estimate","HC3_SE","HC3_CI_low","HC3_CI_high","HC3_p","conventional_SE","conventional_p","R2")
  stopifnot(max(abs(as.matrix(ref[cols])-as.matrix(reg[cols]))) < 1e-9)
  cat("R and archived Python estimates match within 1e-9.\n")
}
print(reg); print(rates)
