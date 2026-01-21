import random
from src.locale import get_content, get_button, get_error
from src.BASE.tg_connection import bot, ikmarkup, kmarkup, btn, ibtn
from src.BASE.data_connection import init_db, wallet
from src.models import Stage, AppSettings, Wallet


init_db()



"""
This module contains functions to send various messages to users via the Telegram bot.
"""


def welcome_msg(chat_id):
    k = ikmarkup()
    k.row(ibtn(get_button(chat_id, "settings_button"), callback_data="settings"))
    k.row(ibtn(get_button(chat_id, "wallet_button"), callback_data="wallet"))
    welcome_text = get_content(chat_id, "welcome_message")
    bot.send_message(chat_id, welcome_text, reply_markup=k)

    user_wallet = Wallet(user_id=str(chat_id))
    if not user_wallet.exists():
        user_wallet.balance = str(0)
        user_wallet.wallet_id = str(random.randint(1000, 999999999))
        user_wallet.insert()


def settings_msg(chat_id):


    k = ikmarkup()
    k.row(ibtn(get_button(chat_id, "back_button"), callback_data="home"))
    settings_text = get_content(chat_id, "settings_message")
    bot.send_message(chat_id, settings_text, reply_markup=k)


def wallet_msg(chat_id):
    buy_coins = ibtn(get_button(chat_id, "buy_button"), callback_data="buy_coins")
    withdraw_coins = ibtn(get_button(chat_id, "withdraw_button"), callback_data="withdraw_coins")

    k = ikmarkup()
    k.row(buy_coins, withdraw_coins)
    wallet_text = get_content(chat_id, "wallet_message").format(balance=Wallet(user_id=str(chat_id)).get().balance)
    k.row(ibtn(get_button(chat_id, "back_button"), callback_data="home"))
    bot.send_message(chat_id, wallet_text, reply_markup=k)

    Stage(user_id=str(chat_id)).update("None")


def buy_coins_msg(chat_id):
    b50 = ibtn("50 Coins", callback_data="buy_c||50")
    b100 = ibtn("100 Coins", callback_data="buy_c||100")
    b200 = ibtn("200 Coins", callback_data="buy_c||200")
    b500 = ibtn("500 Coins", callback_data="buy_c||500")
    b1000 = ibtn("1000 Coins", callback_data="buy_c||1000")

    k = ikmarkup()
    k.row(b50, b100, b200)
    k.row(b500, b1000)
    buy_text = get_content(chat_id, "buy_coins_message")
    k.row(ibtn(get_button(chat_id, "back_button"), callback_data="wallet"))
    bot.send_message(chat_id, buy_text, reply_markup=k)


def buy_coins_process(chat_id, amount, method=None):
    if not method:
        k = ikmarkup()
        btc_button = ibtn("BTC", callback_data=f"buy_c_process||{amount}||btc")
        eth_button = ibtn("ETH", callback_data=f"buy_c_process||{amount}||eth")
        usdt_button = ibtn("USDT", callback_data=f"buy_c_process||{amount}||usdt")
        k.row(btc_button, eth_button, usdt_button)
        msg = get_content(chat_id, "buy_coins_process_message").format(amount=amount)
        k.row(ibtn(get_button(chat_id, "back_button"), callback_data="wallet"))
        bot.send_message(chat_id, msg, reply_markup=k)
    else:
        k = ikmarkup()
        address = wallet[method.lower()]
        k.row(ibtn(get_button(chat_id, "back_button"), callback_data="wallet"))
        msg = get_content(chat_id, "buy_coins_confirmation_message").format(amount=amount, method=method.upper(), address=address)
        bot.send_message(chat_id, msg, reply_markup=k)

        Stage(user_id=str(chat_id)).update(f"confirm_tr_id||{method.lower()}||{amount}")


def confirm_tr_id(user_id, amount, method, tr_id):

    Stage(user_id=str(user_id)).update("None")
    # Send confirmation message to admin group
    admin_group_id = AppSettings("admin_group_id").get()  # Default admin group ID

    approve_button = ibtn("Approve", callback_data=f"approve_tr||{user_id}||{amount}")
    reject_button = ibtn("Reject", callback_data=f"reject_tr||{user_id}||{amount}")

    k = ikmarkup()
    k.row(approve_button, reject_button)
    msg = get_content(admin_group_id, "transaction_confirmation_message").format(user_id=user_id, 
                                                                          name = str(bot.get_chat(user_id).first_name),
                                                                          username = str(bot.get_chat(user_id).username),
                                                                          amount=amount, 
                                                                          method=method.upper(), 
                                                                          tr_id=tr_id)
    bot.send_message(admin_group_id, msg, reply_markup=k)

    # Send confirmation message to user
    k = ikmarkup()
    k.row(ibtn(get_button(user_id, "back_button"), callback_data="wallet"))
    msg = get_content(user_id, "transaction_submitted_message").format(amount=amount, method=method.upper(), tr_id=tr_id)
    bot.send_message(user_id, msg, reply_markup=k)


def approve_transaction(call, user_id, amount):
    chat_id = call.message.chat.id
    message_id = call.message.message_id
    message_text = call.message.text

    w = Wallet(user_id=str(user_id))
    w.add(int(amount))

    new_text = message_text + "\n\n" + get_content(chat_id, "transaction_approved_message").format(by=call.from_user.first_name)

    bot.edit_message_text(text=new_text, chat_id=call.message.chat.id, 
                          message_id=message_id, reply_markup=None)
    
    bot.send_message(int(user_id), get_content(user_id, "transaction_approved_user_message").format(amount=amount))
    

def reject_transaction(call, user_id, amount):
    chat_id = call.message.chat.id
    message_id = call.message.message_id
    message_text = call.message.text

    new_text = message_text + "\n\n" + get_content(chat_id, "transaction_rejected_message").format(by=call.from_user.first_name)

    bot.edit_message_text(text=new_text, chat_id=call.message.chat.id, 
                          message_id=message_id, reply_markup=None)
    
    bot.send_message(int(user_id), get_content(user_id, "transaction_rejected_user_message"))


def withdraw_coins_msg(chat_id):
    btc_button = ibtn("BTC", callback_data="withdraw_coins_process||btc")
    eth_button = ibtn("ETH", callback_data="withdraw_coins_process||eth")
    usdt_button = ibtn("USDT", callback_data="withdraw_coins_process||usdt")
    k = ikmarkup()
    k.row(btc_button, eth_button, usdt_button)
    k.row(ibtn(get_button(chat_id, "back_button"), callback_data="wallet"))
    bot.send_message(chat_id, get_content(chat_id, "withdraw_coins_message"), reply_markup=k)


def withdraw_coins_process(chat_id, method):
    k = ikmarkup()
    k.row(ibtn(get_button(chat_id, "back_button"), callback_data="wallet"))
    msg = get_content(chat_id, "withdraw_coins_process_message").format(method=method.upper())
    bot.send_message(chat_id, msg, reply_markup=k)

    Stage(user_id=str(chat_id)).update(f"withdraw_coins_amount||{method.lower()}")


def withdraw_coins_amount(chat_id, method, amount):
    k = ikmarkup()
    k.row(ibtn(get_button(chat_id, "back_button"), callback_data="wallet"))
    msg = get_content(chat_id, "withdraw_coins_address_message").format(method=method.upper())
    bot.send_message(chat_id, msg, reply_markup=k)

    Stage(user_id=str(chat_id)).update(f"withdraw_coins_address||{method.lower()}||{amount}")


def withdraw_coins_address(chat_id, method, amount, address):
    # Send confirmation message to admin group
    admin_group_id = AppSettings("admin_group_id").get()  # Default admin group ID

    allow_button = ibtn("Allow", callback_data=f"allow_withdraw||{chat_id}||{amount}||{method}")
    deny_button = ibtn("Deny", callback_data=f"deny_withdraw||{chat_id}")

    k = ikmarkup()
    k.row(allow_button, deny_button)
    msg = get_content(int(admin_group_id), "withdraw_coins_confirmation_admin_message").format(amount=amount, 
                                                                             method=method.upper(), 
                                                                             address=address,
                                                                             username=str(bot.get_chat(chat_id).username),
                                                                             user_id=str(chat_id))

    bot.send_message(int(admin_group_id), msg, reply_markup=k)
    Stage(user_id=str(chat_id)).update("None")

    # Send confirmation message to user
    k = ikmarkup()
    k.row(ibtn(get_button(chat_id, "back_button"), callback_data="wallet"))
    msg = get_content(chat_id, "withdraw_coins_confirmation_user_message")
    bot.send_message(chat_id, msg, reply_markup=k)


def allow_withdraw(call, user_id, amount, method):
    chat_id = call.message.chat.id
    message_id = call.message.message_id
    message_text = call.message.text

    w = Wallet(user_id=str(user_id))
    w.subtract(int(amount))

    new_text = message_text + "\n\n" + get_content(chat_id, "withdraw_coins_allowed_message").format(by=call.from_user.first_name)

    bot.edit_message_text(text=new_text, chat_id=call.message.chat.id, 
                          message_id=message_id, reply_markup=None)
    
    bot.send_message(int(user_id), get_content(user_id, "withdraw_coins_allowed_user_message").format(amount=amount, method=method.upper()))


def deny_withdraw(call, user_id):
    chat_id = call.message.chat.id
    message_id = call.message.message_id
    message_text = call.message.text

    new_text = message_text + "\n\n" + get_content(chat_id, "transaction_rejected_message").format(by=call.from_user.first_name)

    bot.edit_message_text(text=new_text, chat_id=call.message.chat.id, 
                          message_id=message_id, reply_markup=None)
    
    bot.send_message(int(user_id), get_content(user_id, "transaction_rejected_user_message"))

