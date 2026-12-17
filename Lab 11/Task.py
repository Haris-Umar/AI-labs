import csv
import math

# ---------- 1. Settings ----------
filename = "student_study_habits_ai_impact.csv"
x_name = "Study_Hours_Per_Day"   # input x
y_name = "Final_Exam_Score"      # output y
pass_mark = 70                   # score above this = PASS (1), otherwise FAIL (0)


fatigue_start = 10
fatigue_penalty = 0.05


def is_number(text):
    try:
        float(text)
        return True
    except ValueError:
        return False


def to_label(v):
    if v > pass_mark:
        return 1
    return 0


# ---------- 2. Read the CSV ----------
f = open(filename, newline="", encoding="utf-8-sig")
rows = list(csv.reader(f))
f.close()

header = rows[0]
x_col = header.index(x_name)
y_col = header.index(y_name)

x_all = []
y_all = []
for row in rows[1:]:
    if x_col < len(row) and y_col < len(row):
        if is_number(row[x_col]) and is_number(row[y_col]):
            x_all.append(float(row[x_col]))
            y_all.append(to_label(float(row[y_col])))
print("Rows used:", len(x_all))

# ---------- 3. Train/test split (every 5th row is test) ----------
x_train, y_train, x_test, y_test = [], [], [], []
for i in range(len(x_all)):
    if i % 5 == 0:
        x_test.append(x_all[i])
        y_test.append(y_all[i])
    else:
        x_train.append(x_all[i])
        y_train.append(y_all[i])

# ---------- 4. Scale x (train data only) ----------
x_max = max(x_train)
x_scaled = []
for v in x_train:
    x_scaled.append(v / x_max)


# ---------- 5. Sigmoid, cost and gradient ----------
def sigmoid(z):
    if z >= 0:
        return 1 / (1 + math.exp(-z))
    e = math.exp(z)
    return e / (1 + e)


def compute_cost(x, y, w, b):
    m = len(x)
    total = 0
    for i in range(m):
        p = sigmoid(w * x[i] + b)
        total = total - (y[i] * math.log(p + 1e-12) + (1 - y[i]) * math.log(1 - p + 1e-12))
    return total / m


def compute_gradient(x, y, w, b):
    m = len(x)
    dj_dw = 0
    dj_db = 0
    for i in range(m):
        error = sigmoid(w * x[i] + b) - y[i]
        dj_db = dj_db + error
        dj_dw = dj_dw + error * x[i]
    return dj_dw / m, dj_db / m


# ---------- 6. Train ----------
w = 0
b = 0
alpha = 0.1

for i in range(50000):
    dj_dw, dj_db = compute_gradient(x_scaled, y_train, w, b)
    w = w - alpha * dj_dw
    b = b - alpha * dj_db
    if i % 500 == 0:
        print("Step", i, "Cost:", round(compute_cost(x_scaled, y_train, w, b), 5))


def model_prob(x_real):
    # probability learned from the data (no fatigue rule)
    return sigmoid(w * (x_real / x_max) + b)


def predict_prob(x_real):
    # model probability, then the manual fatigue penalty
    p = model_prob(x_real)
    if x_real > fatigue_start:
        p = p - fatigue_penalty * (x_real - fatigue_start)
    if p < 0:
        p = 0
    return p


def predict_class(x_real):
    if predict_prob(x_real) >= 0.5:
        return 1
    return 0


def prob_text(x_real):
    p = predict_prob(x_real)
    text = str(round(p, 3)) + " (" + str(round(p * 100)) + "%)"
    if x_real > fatigue_start:
        text = text + " [fatigue penalty applied]"
    return text


# NEW: check that study hours make sense (a day has only 24 hours)
max_seen = max(x_all)   # biggest study hours the model has seen in the data


def is_valid_hours(v):
    if v < 0 or v > 24:
        print("x =", v, "-> INVALID: study hours must be between 0 and 24.")
        return False
    if v > max_seen:
        print("WARNING: x =", v, "is above the data the model learned from (max", max_seen,
              "). Prediction may be unreliable.")
    return True


# ---------- 7. Test on unseen rows ----------
correct = 0
for i in range(len(x_test)):
    if predict_class(x_test[i]) == y_test[i]:
        correct = correct + 1
print("\nAccuracy on test data:", round(correct / len(x_test) * 100, 2), "%")

print("\nFirst test rows:")
for i in range(5):
    print("x =", x_test[i], "| actual =", y_test[i], "| probability =", prob_text(x_test[i]),
          "| predicted =", predict_class(x_test[i]))

# ---------- 8. NEW DATA TEST (for the teacher) ----------
print("\n===== NEW DATA TEST =====")
print("1 = type one value")
print("2 = type several values")
print("3 = load a new CSV file")
choice = input("Choose 1, 2 or 3: ")

if choice == "1":
    v = float(input("Enter x value: "))
    if is_valid_hours(v):
        print("Probability of pass =", prob_text(v), "| Predicted class =", predict_class(v))

elif choice == "2":
    text = input("Enter x values separated by commas: ")
    for part in text.split(","):
        v = float(part)
        if is_valid_hours(v):
            print("x =", v, "-> probability =", prob_text(v), "-> class =", predict_class(v))

elif choice == "3":
    f = open(input("New CSV file name: "), newline="", encoding="utf-8-sig")
    new_rows = list(csv.reader(f))
    f.close()
    xi = new_rows[0].index(x_name)
    correct = 0
    count = 0
    for row in new_rows[1:]:
        if xi < len(row) and is_number(row[xi]):
            x_val = float(row[xi])
            if is_valid_hours(x_val):
                print("x =", x_val, "| probability =", prob_text(x_val), "| predicted =", predict_class(x_val))
                if y_name in new_rows[0] and is_number(row[new_rows[0].index(y_name)]):
                    count = count + 1
                    if predict_class(x_val) == to_label(float(row[new_rows[0].index(y_name)])):
                        correct = correct + 1
    if count > 0:
        print("\nAccuracy on new data:", round(correct / count * 100, 2), "%")
else:
    print("Invalid choice. Run again and type 1, 2 or 3.")