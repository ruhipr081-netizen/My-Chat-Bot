print("smart chatbot started😃(type 'bye') to exit😑")

name = ""

while True:
    user_input=input("you🙄:")
    user_input=user_input.lower()

    #exit🚪
    if "bye"in user_input:
        print("bot: wish we could talk more😭 but byeee")
        break

    #greeting👋
    elif "hello" in user_input or "hi" in user_input:
        print("bot: Hello gurll!!!💅")

    #ask name📛
    elif "my name is" in user_input:
        name = user_input.replace("my name is", "")
        name = name.strip()
        print("bot🤖: nice to meet u," + name + "!✨")

    elif "your name" in user_input:
        print("bot🤖: i am your smart slayer chatbot.😍👌")

    #how are u😟
    elif "how are you" in user_input:
        print ("bot🤖: i am exhausted and tired talking to u😤")

    #personalized response🫵
    elif "who am i" in user_input:
        if name != "":
            print("bot🤖: you are "  + name + "!")
        else:
            print("bot🤖: i dont freaking know so tell me!!")

    #time (simple static example)⌛
    elif "time" in user_input:
        print("bot🤖: i dont have a real-time access because my coder was a begineer😪, but its the time to waste")

    #joke🃏
    elif "joke" in user_input:
        print("bot🤖: what do u call a bookclub that has been stuck with one book for years, the church⛪")

    #help😣
    elif "help" in user_input:
        print("bot🤖: you can say things like hello, tell me your name, ask for a joke, etc or just leave me alone.😊")

    #default response😉
    else:
        print("bot🤖: hmm.... i didn't understand that. try something else! please😥")
