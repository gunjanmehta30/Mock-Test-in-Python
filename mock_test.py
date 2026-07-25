# # # # # # # # # # # from unittest.mock import Mock
# # # # # # # # # # # # database = Mock()

# # # # # # # # # # # # database.connect.return_value = "Connected"

# # # # # # # # # # # # print(database.connect())
 
 
# # # # # # # # # # # api=Mock()
# # # # # # # # # # # api._get_user.return_value={id:1 ,"name":"yes"}
# # # # # # # # # # # print(api.get_user())
# # # # # # # # # # from unittest.mock import Mock

# # # # # # # # # # user = Mock()

# # # # # # # # # # user.name = "yes"

# # # # # # # # # # user.age = 23

# # # # # # # # # # print(user.name)

# # # # # # # # # # print(user.age)
# # # # # # # # # # def add(a,b):
# # # # # # # # # #     return a+b

# # # # # # # # # # from unittest.mock import Mock
# # # # # # # # # # mock_add=Mock(return_value=100)
# # # # # # # # # # print(mock_add(10,20))
# # # # # # # # # from unittest.mock import Mock
# # # # # # # # # service=Mock()
# # # # # # # # # service()
# # # # # # # # # service()
# # # # # # # # # print(service.call_count)
# # # # # # # # from unittest.mock import MagicMock
# # # # # # # # m=MagicMock()
# # # # # # # # m.__len__.return_value=5
# # # # # # # # print(len(m))
# # # # # # # from unittest.mock import MagicMock

# # # # # # # numbers = MagicMock()

# # # # # # # numbers.__getitem__.return_value = 100

# # # # # # # print(numbers[0])
# # # # # # from unittest.mock import MagicMock

# # # # # # items = MagicMock()

# # # # # # items.__iter__.return_value = iter([10,20,30])

# # # # # # for value in items:
# # # # # #     print(value)
# # # # # from unittest.mock import MagicMock

# # # # # obj = MagicMock()

# # # # # obj.__str__.return_value = "Student Object"

# # # # # print(obj)
# # # # from unittest.mock import patch
# # # # @patch("__main__.get_username")
# # # # def test_username(mock_user):
# # # #     mock_user.return_value="Google"
# # # #     assert get_username()=="Google"
# # # from unittest.mock import patch

# # # class Employee:

# # #     def salary(self):
# # #         return 50000

# # # with patch.object(Employee, "salary", return_value=100000):

# # #     emp = Employee()

# # #     print(emp.salary())
# # from unittest.mock import patch

# # class User:

# #     name = "Original"

# #     age = 20

# # with patch.multiple(

# #     User,

# #     name="yes",

# #     age=23

# # ):

# #     print(User.name)

# #     print(User.age)
# from unittest.mock import Mock

# api = Mock()

# api.get.side_effect = [

#     "Google",

#     "Microsoft",

#     "Amazon"

# ]

# print(api.get())

# print(api.get())

# print(api.get())
from unittest.mock import Mock

database = Mock()

database.connect.side_effect = ConnectionError("Database Down")

try:

    database.connect()

except ConnectionError as error:

    print(error)