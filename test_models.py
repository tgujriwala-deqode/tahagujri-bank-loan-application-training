from database import Base
from models import Applicant, LoanApplication

print("Registered database tables:")

for table_name in Base.metadata.tables:
    print(table_name)