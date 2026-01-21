from src.BASE.tg_connection import bot
from src.locale import get_content, get_button, get_error

import src.stg as stg



@bot.message_handler(commands=['start'])
def send_welcome(message):
    chat_id = message.chat.id
    chat_type = message.chat.type
    if chat_type == "private":
        stg.welcome_msg(chat_id)


@bot.message_handler(commands=['set_admin_group'])
def set_admin_group(message):
    chat_id = message.chat.id
    chat_type = message.chat.type
    if chat_type != "private":
        stg.AppSettings("admin_group_id").update(str(chat_id))  # Default admin group ID

        bot.send_message(chat_id, "Admin group has been set to str: {chat_id}".format(chat_id=chat_id))


@bot.message_handler(content_types=['text'])
def send_text(message):
    chat_id = message.chat.id
    chat_type = message.chat.type
    cd = stg.Stage(user_id=str(chat_id)).get().split("||")

    if chat_type == "private":
        if cd[0] == "confirm_tr_id":
            # Process confirmation stage
            method = cd[1]
            amount = cd[2]
            tr_id = message.text.strip()

            stg.confirm_tr_id(chat_id, amount, method, tr_id)

        elif cd[0] == "withdraw_coins_amount":
            # Process withdraw coins amount stage
            try:
                method = cd[1]
                amount = int(message.text.strip())
                balance = stg.Wallet(user_id=str(chat_id)).get().balance
                if amount <= int(balance) and amount > 0:
                    stg.withdraw_coins_amount(chat_id, method, amount)

                else:
                    bot.send_message(chat_id, get_error(chat_id, "invalid_amount"))
            except ValueError:
                bot.send_message(chat_id, get_error(chat_id, "nunbers_only"))
        
        elif cd[0] == "withdraw_coins_address":
            # Process withdraw coins address stage
            method = cd[1]
            amount = cd[2]
            address = message.text.strip()

            stg.withdraw_coins_address(chat_id, method, amount, address)

    else:
        print(f"Received message in {chat_type} chat: {message.text}")


@bot.callback_query_handler(func=lambda call: True)
def callback_inline(call):
    chat_id = call.message.chat.id
    chat_type = call.message.chat.type
    cd = call.data.split("||")

    def dm():
        try:
            bot.delete_message(chat_id, call.message.message_id)
        except:
            pass

    if chat_type == "private":
        if cd[0] == "home":
            stg.welcome_msg(chat_id)
            dm()

        elif cd[0] == "wallet":
            stg.wallet_msg(chat_id)
            dm()

        elif cd[0] == "settings":
            stg.settings_msg(chat_id)
            dm()
        
        elif cd[0] == "buy_coins":
            stg.buy_coins_msg(chat_id)
            dm()
        
        elif cd[0] == "withdraw_coins":
            stg.withdraw_coins_msg(chat_id)
            dm()
        
        elif cd[0] == "buy_c":
            amount = cd[1]
            stg.buy_coins_process(chat_id, amount)
            dm()
        
        elif cd[0] == "buy_c_process":
            amount = cd[1]
            method = cd[2]
            stg.buy_coins_process(chat_id, amount, method)
            dm()

        elif cd[0] == "withdraw_coins_process":
            method = cd[1]
            stg.withdraw_coins_process(chat_id, method)
            dm()

    elif chat_type in ["group", "supergroup"]:
        if cd[0] == "approve_tr":
            amount = cd[2]
            user_id = cd[1]
            stg.approve_transaction(call, user_id, amount)

        elif cd[0] == "reject_tr":
            amount = cd[2]
            user_id = cd[1]
            stg.reject_transaction(call, user_id, amount)

        elif cd[0] == "allow_withdraw":
            user_id = cd[1]
            method = cd[2]
            amount = cd[3]


            stg.allow_withdraw(call, user_id, method, amount)

        elif cd[0] == "deny_withdraw":
            user_id = cd[1]
            stg.deny_withdraw(call, user_id)



bot.polling(none_stop=True)