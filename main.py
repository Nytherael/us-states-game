import turtle
import pandas

def write_state(user_answer):
    coordinates = states_data[states_data.state == user_answer]
    writer.speed("fastest")
    writer.hideturtle()
    writer.penup()
    writer.goto(coordinates.x.item(), coordinates.y.item())
    writer.write(user_answer)

game_is_on = True
states_guessed_correctly = []
states_data = pandas.read_csv("50_states.csv")

states = states_data.state.to_list()

writer = turtle.Turtle()

screen = turtle.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.addshape(image)

turtle.shape(image)

while game_is_on:

    if len(states_guessed_correctly) == 50:
        turtle.write("You Win!", align="center", font=("Arial",20,"bold"))
    else:
        answer = screen.textinput(title=f"{len(states_guessed_correctly)}/50", prompt="Enter State Name").title()
        if answer == "Exit":
            #**********************
            #* List Comprehension *
            #**********************
            # list = [<new_item> for <item> in <list> if <test>]
            missing_states = [state for state in states if state not in states_guessed_correctly]
            new_data = pandas.DataFrame(missing_states)
            new_data.to_csv("states_to_learn.csv")
            break

        # for state in states:
        if answer in states and answer not in states_guessed_correctly:
            # TODO: Create a method to print the state on the map
            write_state(answer)
            states_guessed_correctly.append(answer)
