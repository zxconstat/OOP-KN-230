class MyName:
    """Користувач із порядковим номером та електронною адресою."""
    total_names = 0

    def __init__(self, name=None):
        name = "Anonymous" if name is None else name
        if not isinstance(name, str) or not name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")
        self.name = name[0].upper() + name[1:]
        MyName.total_names += 1
        self.my_id = MyName.total_names

    @property
    def whoami(self):
        return f"My name is {self.name}"

    @property
    def my_email(self):
        return self.create_email()

    def create_email(self, domain="itcollege.lviv.ua"):
        return f"{self.name}@{domain}"

    @classmethod
    def anonymous_user(cls):
        return cls()

    @staticmethod
    def say_hello(message="Hello to everyone!"):
        return f"You say: {message}"

    def count_letters(self):
        return len(self.name)

    @property
    def full_name(self):
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def save_to_file(self, filename="users.txt"):
        with open(filename, "a", encoding="utf-8") as file:
            file.write(self.full_name + "\n")


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    names = ("Bohdan", "Marta", None, "Іван")
    users = [MyName(name) for name in names]
    assert MyName.total_names == len(names)
    assert [user.name for user in users] == ["Bohdan", "Marta", "Anonymous", "Іван"]
    for user in users:
        print(user.full_name, "| літер:", user.count_letters())
    print(f"len(names) = {len(names)}, total_names = {MyName.total_names}")

    lowercase = MyName("олена")
    assert lowercase.name == "Олена"
    print(lowercase.whoami)
    print(MyName.say_hello())
    print(MyName.say_hello("Привіт, КН-230!"))
    assert users[-1].create_email("example.org") == "Іван@example.org"
    print("Інший домен:", users[-1].create_email("example.org"))
    for invalid in ("Іван7", "Іван!", "", "Іван Сенченко"):
        before = MyName.total_names
        try:
            MyName(invalid)
        except ValueError as error:
            print(f"{invalid!r} → ValueError: {error}")
            assert str(error) == "Ім'я може містити лише літери!"
            assert MyName.total_names == before
        else:
            raise AssertionError(f"Ім’я {invalid!r} мало викликати помилку")
    assert MyName.anonymous_user().name == "Anonymous"

    with TemporaryDirectory() as directory:
        output = Path(directory) / "users.txt"
        users[0].save_to_file(output)
        assert output.read_text(encoding="utf-8").splitlines() == [users[0].full_name]
        users[-1].save_to_file(output)
        lines = output.read_text(encoding="utf-8").splitlines()
        assert lines == [users[0].full_name, users[-1].full_name]
        print("Два дописані записи:")
        for line in lines:
            print(line)
