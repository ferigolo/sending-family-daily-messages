# Define your contacts here.
# Make sure phone numbers include the country code (e.g., +55...)
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Contact:
    name: str
    phone: str
    birthday: datetime | None = None

    @property
    def is_its_birthday(
        self,
    ):
        return (
            bool(self.birthday)
            and self.birthday.date().day == datetime.now().day
            and self.birthday.date().month == datetime.now().month
        )


CONTACTS = [
    Contact(name="Dad", phone="+5555984261112", birthday=datetime(1957, 7, 16)),
    Contact(name="Mom", phone="+5555991925217", birthday=datetime(1964, 5, 16)),
]
