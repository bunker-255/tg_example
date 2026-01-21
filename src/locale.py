class Content:
    welcome_message = {
        "en": """<b>Welcome to the Bot!</b>
This bot helps you manage your tasks efficiently.
To get started, use the /start command.""",
        "ru": """<b>Добро пожаловать в Бот!</b>
Этот бот поможет вам эффективно управлять вашими задачами.
Чтобы начать, используйте команду /start.""",
        "he": """<b>ברוכים הבאים לבוט!</b>
הבוט הזה יעזור לך לנהל את המשימות שלך ביעילות.
להתחילה, השתמש בפקודת /start."""
    }
    wallet_message = {
        "en": """<b>Your Wallet</b>

<i>Your current balance:</i> {balance} coins.""",
        "ru": """<b>Ваш Кошелек</b>

<i>Ваш текущий баланс:</i> {balance} монет.""",
        "he": """<b>ארנק שלך</b>

<i>היתרה הנוכחית שלך:</i> {balance} מטבעות."""
    }
    buy_coins_message = {
        "en": """<b>Buy Coins</b>

Select the amount of coins you wish to purchase.""",
        "ru": """<b>Купить Монеты</b>

Выберите количество монет, которые вы хотите купить.""",
        "he": """<b>קנה מטבעות</b>

בחרו כמות מטבעות שברצו לקנות."""
    }
    settings_message = {
        "en": """<b>Settings</b>
        
Choose the desired setting to configure.""",
        "ru": """<b>Настройки</b>
        
Выберите требуемый параметр для настроек.""",
        "he": """<b>הגדרות</b>
        
בחר את ההגדרה הרצויה לתצורה."""
    }
    transaction_confirmation_message = {
        "en": """<b>Transaction Confirmation</b>

User ID: {user_id}
Name: {name}
Username: {username}
Amount: {amount} coins
Method: {method}
Transaction ID: {tr_id}""",
        "ru": """<b>Подтверждение Транзакции</b>

ID Пользователя: {user_id}
Имя: {name}
Имя пользователя: {username}
Сумма: {amount} монет
Метод: {method}
ID Транзакции: {tr_id}""",
        "he": """<b>אישור עסקה</b>

מזהה משתמש: {user_id}
שם: {name}
שם משתמש: {username}
סכום: {amount} מטבעות
שיטה: {method}
מזהה עסקה: {tr_id}"""
    }
    transaction_submitted_message = {
        "en": """<b>Transaction Submitted</b>
Your transaction of {amount} coins via {method} has been submitted to the admin for approval.
Transaction ID: {tr_id}""",
        "ru": """<b>Транзакция отправлена</b>
Ваша транзакция на сумму {amount} монет через {method} была отправлена на одобрение администратору.
ID Транзакции: {tr_id}""",
        "he": """<b>עסקה שולמה</b>
העסקה שלך של {amount} מטבעות באמצעות {method} נשלמה למנהל לאישור.
מזהה עסקה: {tr_id}"""
    }
    buy_coins_process_message = {
        "en": """<b>Buy Coins - Process</b>
You have chosen to buy {amount} coins.
Please select your preferred payment method.""",
        "ru": """<b>Купить Монеты - Процесс</b>
Вы выбрали покупку {amount} монет.
Пожалуйста, выберите предпочитаемый способ оплаты.""",
        "he": """<b>קנה מטבעות - פרוצס</b>
בחרתם לקנות {amount} מטבעות.
אנא בחרו את שיטת התשלום שברצו."""
    }
    buy_coins_confirmation_message = {
        "en": """<b>Buy Coins - Confirmation</b>
You have chosen to buy {amount} coins via {method}.

Send the selected amount to the following {method} address:
<code>{address}</code>
Please confirm the transaction by sending the transaction ID.""",
        "ru": """<b>Купить Монеты - Подтверждение</b>
Вы выбрали покупку {amount} монет через {method}.

Отправьте выбранную сумму на следующий {method} адрес:
<code>{address}</code>
Пожалуйста, подтвердите транзакцию отправив ID транзакции.""",
        "he": """<b>קנה מטבעות - אישור</b>
בחרתם לקנות {amount} מטבעות באמצעות {method}.
שלחו את הסכום הנבחר לכתובת {method} הבאה:
<code>{address}</code>
אנא אשרו את העסקה שלכם על ידי שליחת מזהה עסקה."""
    }
    transaction_rejected_message = {
        "en": """<b>Transaction Rejected by {by}</b>""",
        "ru": """<b>Transaction Rejected by {by}</b>""",
        "he": """<b>Transaction Rejected by {by}</b>"""
    }
    transaction_rejected_user_message = {
        "ru": """<b>Transaction Rejected</b>
Пополнение счета было отклонено системой. Пожалуйста, свяжитесь с поддержкой для получения дополнительной информации.""",
        "en": """<b>Transaction Rejected</b>
Deposit was rejected by the system. Please contact support for additional information.""",
        "he": """<b>Transaction Rejected</b>
Deposit was rejected by the system. Please contact support for additional information."""
    }
    transaction_approved_message = {
        "en": """<b>Transaction Approved by {by}</b>""",
        "ru": """<b>Transaction Approved by {by}</b>""",
        "he": """<b>Transaction Approved by {by}</b>"""
    }
    transaction_approved_user_message = {
        "en": """<b>Transaction Approved</b>

Your deposit of {amount} coins has been approved and added to your wallet.""",
        "ru": """<b>Транзакция Одобрена</b>

Ваше пополнение {amount} монет было одобрено и добавлено в ваш кошелек.""",
        "he": """<b>Transaction Approved</b>

Your deposit of {amount} coins has been approved and added to your wallet."""
    }
    withdraw_coins_message = {
        "en": """<b>Withdraw Coins</b>
Select the method to withdraw coins.""",
        "ru": """<b>Вывод Монет</b>
Выберите метод вывода монет""",
        "he": """<b>משוך מטבעות</b>
בחר את השיטה למשיכת מטבעות."""
    }
    withdraw_coins_process_message = {
        "en": """<b>Withdraw Coins - Process</b>

You have chosen to withdraw coins via {method}.
Send the amount you wish to withdraw.""",
        "ru": """<b>Вывод Монет - Процесс</b>

Вы выбрали вывод монет через {method}.
Отправьте сумму, которую вы хотите вывести.""",
        "he": """<b>משוך מטבעות</b>

בחרתם למשוך מטבעות באמצעות {method}.
שלחו את הסכום שברצונכם למשוך."""
    }
    withdraw_coins_address_message = {
        "en": """<b>Withdraw Coins - Address</b>

Please enter the {method} address where you want to receive your coins.""",
        "ru": """<b>Вывод Монет - Адрес</b>

Пожалуйста, введите {method} адрес, на который вы хотите получить свои монеты.""",
        "he": """<b>משוך מטבעות - כתובת</b>

אנא הזן את כתובת ה-{method} שבה ברצונך לקבל את המטבעות שלך."""
    }
    withdraw_coins_confirmation_admin_message = {
        "en": """<b>Withdraw Coins</b>

User: @{username} (<code>{user_id}</code>)
Amount: {amount} coins
Method: {method}
Address: {address}
""",
        "ru": """<b>Вывод Монет</b>

Пользователь: @{username} (<code>{user_id}</code>)
Сумма: {amount} монет
Метод: {method}
Адрес: {address}
""",
        "he": """<b>משוך מטבעות</b>

משתמש: @{username} (<code>{user_id}</code>)
סכום: {amount} מטבעות
שיטה: {method}
כתובת: {address}
"""
    }
    withdraw_coins_confirmation_user_message = {
        "en": """<b>Withdraw Request Submitted</b>

Your withdrawal request has been submitted.
Please wait for the admin to approve your request.""",
        "ru": """<b>Заявка на вывод</b>

Ваша заявка на вывод отправлена.
Пожалуйста, ожидайте одобрения администратором.""",
        "he": """<b>בקשת משוך נשלחה</b>

הבקשה שלך למשוך נשלחה.
אנא המתן את האישור של המנהל."""
    }
    withdraw_coins_allowed_message = {
        "en": """\n\n✅ Withdrawal approved by {by}.""",
        "ru": """\n\n✅ Вывод одобрен администратором {by}.""",
        "he": """\n\n✅ משוך מוכן על ידי {by}."""
    }
    withdraw_coins_allowed_user_message = {
        "en": """<b>Withdrawal Approved</b>

Your withdrawal of {amount} coins has been approved.""",
        "ru": """<b>Вывод одобрен</b>

Ваш вывод {amount} монет одобрен.""",
        "he": """<b>משוך מוכן</b>

המשוך שלך בסכום {amount} מטבעות מוכן."""
    }
    transaction_rejected_message = {
        "en": """<b>Transaction Rejected by {by}</b>""",
        "ru": """<b>Транзакция отклонена администратором {by}</b>""",
        "he": """<b>טרנזקציה נדחתה על ידי {by}</b>"""
    }
    transaction_rejected_user_message = {
        "en": """<b>Transaction Rejected</b>

Your transaction has been rejected.""",
        "ru": """<b>Транзакция отклонена</b>

Ваша транзакция отклонена.""",
        "he": """<b>טרנזקציה נדחתה</b>

הטרנזקציה שלך נדחתה."""
    }




class Buttons:
    back_button = {
        "en": "Back",
        "ru": "Назад",
        "he": "חזרה"
    }
    settings_button = {
        "en": "Settings",
        "ru": "Настройки",
        "he": "הגדרות"
    }
    wallet_button = {
        "en": "Wallet",
        "ru": "Кошелек",
        "he": "ארנק"
    }
    buy_button = {
        "en": "Buy Coins",
        "ru": "Купить монеты",
        "he": "קנה מטבעות"
    }
    withdraw_button = {
        "en": "Withdraw",
        "ru": "Вывести",
        "he": "משוך"
    }



class Errors:
    invalid_amount = {
        "en": "❌ Invalid amount entered. Please enter a valid number.",
        "ru": "❌ Введена неверная сумма. Пожалуйста, введите правильное число.",
        "he": "❌ סכום שהוזן אינו חוקי. אנא הזן מספר תקף."
    }
    nunbers_only = {
        "en": "❌ Please enter numbers only.",
        "ru": "❌ Пожалуйста, вводите только цифры.",
        "he": "❌ אנא הזן רק מספרים."
    }

def get_content(user_id, content_code):
    from src.models import Language

    user_language = Language(user_id).get()

    return eval(f"Content.{content_code}")[user_language]


def get_button(user_id, button_code):
    from src.models import Language

    user_language = Language(user_id).get()

    return eval(f"Buttons.{button_code}")[user_language]


def get_error(user_id, error_code):
    from src.models import Language

    user_language = Language(user_id).get()

    return eval(f"Errors.{error_code}")[user_language]