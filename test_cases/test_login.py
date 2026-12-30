from pages.LoginPage import Login

from time import sleep

from utilities.login_excelread import read_second_row
user,passw = read_second_row()


def testcase1(sample):
    ob = Login(sample)

    ob.enter_username(user)
    ob.enter_password(passw)
    ob.click_login()
    sleep(4)
    assert sample.current_url=='https://www.saucedemo.com/inventory.html'