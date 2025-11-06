import matplotlib.pyplot as plt

# Enable interactive mode
plt.ion()

# Initialize data
x_data = []
y_data = []

# Create figure and axis
fig, ax = plt.subplots()
line, = ax.plot([], [], 'bo-')  # blue circle markers with line

# Setup axis
ax.set_title("Live Updating Graph")
ax.set_xlabel("Entry Number")
ax.set_ylabel("Input Value")

counter = 0

print("Enter numbers one at a time. Type 'exit' to quit.\n")

while True:
    user_input = input("Enter number: ")

    if user_input.lower() == 'exit':
        break

    try:
        value = float(user_input)
        x_data.append(counter)
        y_data.append(value)
        counter += 1

        # Update the line data
        line.set_xdata(x_data)
        line.set_ydata(y_data)

        # Rescale the axes
        ax.relim()
        ax.autoscale_view()

        # Redraw the canvas
        fig.canvas.draw_idle()
        plt.pause(0.1)  # Allow GUI event loop to process

    except ValueError:
        print("❌ Invalid input. Please enter a valid number or type 'exit'.")

# Keep the window open after exiting input loop
plt.ioff()
plt.show()
