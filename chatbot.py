"""chatbot.py - tiny rule based chatbot demo
"""
KB = {
    'hours': 'We operate Mon-Fri 9am-5pm',
    'refund': 'Refunds are processed within 7 business days.'
}

def answer(query):
    q = query.lower()
    for k,v in KB.items():
        if k in q:
            return v
    return 'Please contact support@company.com for detailed help.'

if __name__ == '__main__':
    print(answer('What are your hours?'))
