#wap to give different between current systemday and after one year
from datetime import datetime, timedelta
today = datetime.now()
after_one_year = today + timedelta(days=365)
difference = after_one_year - today
print("Today' Date:", today)
print("Date After One Year:", after_one_year)
print("Difference:", difference)
