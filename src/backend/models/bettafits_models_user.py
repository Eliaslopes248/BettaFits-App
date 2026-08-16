from datetime import date, datetime
from dataclasses import dataclass

@dataclass(frozen=True)
class UserModel:
    """This class represents the model for users table."""
    user_id:        str
    first_name:     str
    last_name:      str
    date_of_birth:  date
    username:       str
    password_hash:  str
    user_email:     str
    joined_at:      datetime

    def ToJSON(self,
        user_id:        bool = True,
        first_name:     bool = True,
        last_name:      bool = True,
        date_of_birth:  bool = True,
        username:       bool = True,
        password_hash:  bool = True,
        user_email:     bool = True,
        joined_at:      bool = True
    ):
        """"This method will turn a Model into a dict."""
        # Holds data for each columns
        row = []

        if user_id:
            row.append(("user_id", self.user_id))

        if first_name:
            row.append(("first_name", self.first_name))

        if last_name:
            row.append(("last_name", self.last_name))

        if date_of_birth:
            row.append(("date_of_birth", self.date_of_birth))

        if username:
            row.append(("username", self.username))

        if password_hash:
            row.append(("password_hash", self.password_hash))

        if user_email:
            row.append(("user_email", self.user_email))

        if joined_at:
            row.append(("joined_at", self.joined_at))

        # convert to json dict
        json = {}

        for pair in row:
            json[pair[0]] = pair[1]

        return json

    def ToInsertRow(self,
        user_id:        bool = True,
        first_name:     bool = True,
        last_name:      bool = True,
        date_of_birth:  bool = True,
        username:       bool = True,
        password_hash:  bool = True,
        user_email:     bool = True,
        joined_at:      bool = True
    ) -> tuple:
        """This method will turn a object into a row with selected columns."""
        # Holds data for each columns
        row = []

        # Add columns if allowed
        if user_id:
            row.append(self.user_id)
        if first_name:
            row.append(self.first_name)
        if last_name:
            row.append(self.last_name)
        if date_of_birth:
            row.append(self.date_of_birth)
        if username:
            row.append(self.username)
        if password_hash:
            row.append(self.password_hash)
        if user_email:
            row.append(self.user_email)
        if joined_at:
            row.append(self.joined_at)

        return tuple(row)
