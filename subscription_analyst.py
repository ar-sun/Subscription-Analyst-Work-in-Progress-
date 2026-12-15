"""
Idea: take in a list of emails in an inbox, how many are getting read,
    and whether cancelling subscriptions would help increase or decrease that number

This currently doesn't account for taking in data about how many emails a user reads per day,
    but that should be integrated in the future
"""

class Subscription:
    """
    Defines a subscription that an email may be part of

    Attributes:
        company: name of company / newsletter sending it
        paid: True if yes, False if not
        price: Integer of price per month if it is paid (zero if it's free)
    """

    company: str
    paid: bool
    price: int

    def __init__(self, company: str):
        """Constructor for Subscription

        Initially sets subscription to be free and cost $0 consequently

        Arguments:
            company: name of company or newsletter that sends the subscription emails
        """
        assert type(company) == str

        self.company = company
        self.paid = False
        self.price = 0

    def __repr__(self):
        """Returns a debugging-friendly representation of this Subscription"""

        return f'Subscription \n' + \
                f'(company = {self.company}) \n' + \
                f'(paid = {self.paid}) \n' + \
                f'(price = {self.price}) \n'

    def assign_price(self, num: int) -> None:
        """
        Assigns or updates the price of a Subscription
        Also changes paid to False if num is 0 (cancelled subscription)
            or changes paid to True if num is non-zero (just added the paid premium)

        Arguments:
            num: price per month of the Subscription
        """
        self.price = num
        if num == 0:
            self.paid = False
        else:
            self.paid = True

class Email:
    """
    Defines an email in an inbox

    Attributes:
        subscription: Subscription object if it is part of a subscription,
            otherwise None, meaning it's a normal email
        read: True if read, False if not
        important: True if yes, False if not
    """

    subscription: Subscription | None
    read: bool
    important: bool

    def __init__(self):
        """ Constructor for Email

        Initially creates an email that's not part of a subscription
            has not been read
            and also not important (thus normal)

        Arguments:
            None
        """
        self.subscription = None
        self.read = False
        self.important = False

    def __repr__(self):
        """Returns a debugging-friendly representation of this Email"""

        return f'Email \n' + \
                f'(subscription = {self.subscription}) \n' + \
                f'(read = {self.read}) \n' + \
                f'(important = {self.important})'

    def cancel_subscription(self):
        """Cancels the Subscription for an Email
            Also alters the price details of the Subscription itself
        """
        if self.subscription is not None:
            self.subscription.assign_price(0)
            self.subscription = None

class Inbox:
    """
    Defines an inbox (which is just a sorted compliation of Emails)

    Attributes:
        read: list of Emails already read
        unread: list of Emails not read (so opposite of read list)
        important: list of Emails marked as important
    """

    read: list[Email]
    unread: list[Email]
    important: list[Email]

    def __init__(self):
        """ Constructor for Inbox

        Makes an initial blank inbox with no Emails

        Arguments:
            None
        """

        self.read = []
        self.unread = []
        self.important = []

    def __repr__(self):
        """Returns a debugging-friendly representation of this Inbox
            Though I'm not really sure how helpful this will be with a full Inbox"""

        return f'Inbox \n' + \
                f'(list of read = {self.read}) \n' + \
                f'(list of unread = {self.unread}) \n' + \
                f'(list of important = {self.important}) \n'

    def total_emails(self) -> int:
        """ Gives total number of emails from read & unread"""
        total = len(self.read) + len(self.unread)
        return total

    def percentage_read(self) -> float:
        """Returns percentage of the Emails in the Inbox that have been read"""
        if len(self.read) + len(self.unread) == 0:
            return 0
        else:
            total = len(self.read) + len(self.unread)
            return len(self.read)/total

    def check_existing_email(self, email: Email) -> bool:
        """ Checks if an email is already in the Inbox
            Prevents duplicates from being added to the Inbox

            Arguments:
                email: the Email to potentially add to the inbox
        """
        duplicate = False
        if email in self.read or email in self.unread:
            duplicate = True

        return duplicate

    def add_email(self, email: Email) -> None:
        """ Adds and sorts an Email into the corresponding lists
            Note: read or unread will have overlapping Emails with the important section
                They are not mutally exclusive

            Arguments:
                email: the Email to add to the Inbox
        """
        if not self.check_existing_email(email):
            if email.read == True:
                self.read.append(email)
            else:
                self.unread.append(email)

            if email.important == True:
                self.important.append(email)

    def subscription_emails(self, subscription: str) -> list[Email]:
        """ Takes in the name of a subscription and returns a list of Emails from that subscription

            Arguments:
                subscription: name of the company/newsletter Inbox is filtering emails from
        """

        total_emails = []
        for email in self.read:
            if email.subscription is not None and email.subscription.company == subscription:
                total_emails.append(email)
        for email in self.unread:
            if email.subscription is not None and email.subscription.company == subscription:
                total_emails.append(email)

        return total_emails

    def keep_subscription(self, subscription: str) -> bool:
        """ Advises whether to cancel or maintain a subscription based on whether current read rates
                for emails from that subscription is 50% or over

            Returns True to advise to keep a Subscription, False to cancel a subscription

            Arguments:
                subscription: name of the company/newsletter Inbox is filtering emails from
        """
        subscription_emails = self.subscription_emails(subscription)
        read = 0

        for email in subscription_emails:
            if email.read == True:
                read += 1

        if read/len(subscription_emails) < .5:
            return False
        else:
            return True

""" EXAMPLE / MAIN FRAME """

if __name__ == "__main__":
    sub = Subscription("Tech Weekly")
    sub.assign_price(10)

    email1 = Email()
    email1.subscription = sub
    email1.read = True

    email2 = Email()
    email2.subscription = sub
    email2.important = True

    inbox = Inbox()
    inbox.add_email(email1)
    inbox.add_email(email2)

    print(f"Advise to keep susbcription? {inbox.keep_subscription("Tech Weekly")}")
    print(f"Percentage read: {inbox.percentage_read():.0%}")
