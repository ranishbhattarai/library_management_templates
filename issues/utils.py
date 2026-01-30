from datetime import date

def days_left(issue):
    if issue.return_date:
        return (issue.return_date - date.today()).days
    return None