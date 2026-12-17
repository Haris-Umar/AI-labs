# ---------- 1. Data ----------
# x = city population (in 10,000s)
# y = restaurant profit (in $10,000)
x_train = [6.1101, 5.5277, 8.5186, 7.0032, 5.8598, 8.3829, 7.4764,
           8.5781, 6.4862, 5.0546, 14.164, 12.828, 19.0, 20.27]
y_train = [17.592, 9.1302, 13.662, 11.854, 6.8233, 11.886, 4.3483,
           12.0, 6.5987, 3.8166, 15.505, 13.176, 22.638, 21.767]


# ---------- 2. Cost: how wrong is the line? ----------
def compute_cost(x, y, w, b):
    m = len(x)                      # number of data points
    total = 0

    for i in range(m):
        prediction = w * x[i] + b   # the line's guess
        error = prediction - y[i]   # guess minus real value
        total = total + error * error

    return total / (2 * m)


# ---------- 3. Gradient: which way should w and b move? ----------
def compute_gradient(x, y, w, b):
    m = len(x)
    dj_dw = 0
    dj_db = 0

    for i in range(m):
        prediction = w * x[i] + b
        error = prediction - y[i]
        dj_db = dj_db + error
        dj_dw = dj_dw + error * x[i]

    return dj_dw / m, dj_db / m


# ---------- 4. Gradient descent: take small steps to improve ----------
w = 0            # starting slope
b = 0            # starting intercept
alpha = 0.01     # step size (learning rate)

for i in range(1500):
    dj_dw, dj_db = compute_gradient(x_train, y_train, w, b)
    w = w - alpha * dj_dw
    b = b - alpha * dj_db

    if i % 300 == 0:
        print("Step", i, "Cost:", compute_cost(x_train, y_train, w, b))

print("Final w:", w)
print("Final b:", b)


# ---------- 5. Predict ----------
print("Profit for 35,000 people: $", (3.5 * w + b) * 10000)
print("Profit for 70,000 people: $", (7.0 * w + b) * 10000)