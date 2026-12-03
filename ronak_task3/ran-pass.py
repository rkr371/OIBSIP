
import secrets
import string
import ipywidgets as widgets
from IPython.display import display, HTML

# Password History
password_history = []

# Character Sets
UPPERCASE = string.ascii_uppercase
LOWERCASE = string.ascii_lowercase
NUMBERS = string.digits
SYMBOLS = string.punctuation

AMBIGUOUS = "0Ool1I"


# Password Generator Function
def generate_password(length, use_upper, use_lower,
                      use_numbers, use_symbols, exclude_ambiguous):

    char_sets = []

    if use_upper:
        char_sets.append(UPPERCASE)

    if use_lower:
        char_sets.append(LOWERCASE)

    if use_numbers:
        char_sets.append(NUMBERS)

    if use_symbols:
        char_sets.append(SYMBOLS)

    # Validate character selection
    if len(char_sets) < 2:
        return None, "Select at least 2 character types!"

    if length < 8:
        return None, "Password length must be at least 8!"

    # Exclude ambiguous characters
    if exclude_ambiguous:
        char_sets = [
            ''.join(c for c in charset if c not in AMBIGUOUS)
            for charset in char_sets
        ]

    # Select one character from every chosen type
    password_chars = [
        secrets.choice(charset) for charset in char_sets
    ]

    # Combine selected character sets
    all_chars = ''.join(char_sets)

    # Fill remaining length
    for _ in range(length - len(password_chars)):
        password_chars.append(secrets.choice(all_chars))

    # Secure shuffle
    secrets.SystemRandom().shuffle(password_chars)

    password = ''.join(password_chars)

    return password, None


# Password Strength Checker
def check_strength(password, selected_types):

    score = 0

    if len(password) >= 8:
        score += 1

    if len(password) >= 12:
        score += 1

    if len(password) >= 16:
        score += 1

    if selected_types >= 3:
        score += 1

    if score <= 2:
        return "Weak"

    elif score <= 3:
        return "Medium"

    else:
        return "Strong"


# GUI Widgets
title = widgets.HTML(
    "<h2>🔐 Random Password Generator</h2>"
    "<p>Generate strong and secure passwords</p>"
)

length_slider = widgets.IntSlider(
    value=16,
    min=8,
    max=64,
    step=1,
    description="Length:",
    continuous_update=False
)

upper_check = widgets.Checkbox(
    value=True,
    description="Uppercase (A-Z)"
)

lower_check = widgets.Checkbox(
    value=True,
    description="Lowercase (a-z)"
)

number_check = widgets.Checkbox(
    value=True,
    description="Numbers (0-9)"
)

symbol_check = widgets.Checkbox(
    value=True,
    description="Symbols (!@#$)"
)

ambiguous_check = widgets.Checkbox(
    value=False,
    description="Exclude ambiguous characters"
)

generate_button = widgets.Button(
    description="Generate Password",
    button_style="success",
    icon="refresh"
)

copy_button = widgets.Button(
    description="Copy to Clipboard",
    button_style="info",
    icon="copy"
)

password_output = widgets.Text(
    value="",
    description="Password:",
    placeholder="Generated password",
    layout=widgets.Layout(width="90%")
)

strength_output = widgets.HTML(
    value="<b>Password Strength:</b> Not generated"
)

history_output = widgets.HTML(
    value="<b>History:</b> No passwords generated"
)

message_output = widgets.HTML(value="")


# Generate Button Function
def on_generate_clicked(button):

    password, error = generate_password(
        length_slider.value,
        upper_check.value,
        lower_check.value,
        number_check.value,
        symbol_check.value,
        ambiguous_check.value
    )

    if error:
        message_output.value = (
            f"<p style='color:red'>{error}</p>"
        )
        return

    message_output.value = ""

    password_output.value = password

    selected_types = sum([
        upper_check.value,
        lower_check.value,
        number_check.value,
        symbol_check.value
    ])

    strength = check_strength(password, selected_types)

    strength_output.value = (
        f"<h3>Password Strength: {strength}</h3>"
    )

    # Save only in session memory
    password_history.insert(0, password)

    # Keep last 5 passwords
    del password_history[5:]

    history_output.value = (
        "<b>Last 5 Generated Passwords:</b><br>"
        + "<br>".join(password_history)
    )

    # Automatically copy password
    try:
        import pyperclip
        pyperclip.copy(password)

        message_output.value = (
            "<p style='color:green'>"
            "Password generated and copied!"
            "</p>"
        )

    except Exception:
        message_output.value = (
            "<p>Password generated. "
            "Clipboard unavailable in this environment.</p>"
        )


# Copy Button Function
def on_copy_clicked(button):

    if password_output.value:

        from IPython.display import Javascript, display

        safe_password = password_output.value.replace(
            "\\", "\\\\"
        ).replace("'", "\\'")

        display(Javascript(
            f"navigator.clipboard.writeText('{safe_password}');"
        ))

        message_output.value = (
            "<p style='color:green'>Copied to clipboard!</p>"
        )


# Connect Buttons
generate_button.on_click(on_generate_clicked)
copy_button.on_click(on_copy_clicked)


# Display GUI
display(title)
display(length_slider)

display(upper_check)
display(lower_check)
display(number_check)
display(symbol_check)
display(ambiguous_check)

display(generate_button)
display(password_output)
display(copy_button)

display(strength_output)
display(history_output)
display(message_output)
