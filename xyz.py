from datetime import datetime, timedelta
cs_date=datetime.now()
print("current system date is",cs_date)
fd_1yr=cs_date+timedelta(days=365)
print("date after 1 year",fd_1yr)
diff=fd_1yr-cs_date
print("diff",diff)
#wap to handle nameerror ,valueerror,indexerror,keyerrorand ioerror
