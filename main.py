
import tkinter as tk
from tkinter import ttk

# Troubleshooting information add more 
troubleshooting = {
    "Power Troubleshooting": {
        "Server will not power on": [
            "1. Check that the server is connected to rack power.",
            "2. Inspect power cables for loose connections.",
            "3. Check the PSU status lights.",
            "4. Verify that the rack power source is working.",
            "5. Check for hardware faults or system alerts.",
            "6. Escalate if the server still will not power on."
        ],
        "PSU Failure": [
            "1. Check the PSU status indicator.",
            "2. Inspect the power cable connection.",
            "3. Check for power supply alerts in the system logs.",
            "4. Verify redundant power is available.",
            "5. Follow approved procedures for PSU replacement."
        ]
    },

    "Boot Troubleshooting": {
        "Server fails POST": [
            "1. Record any POST error messages.",
            "2. Check the system event logs.",
            "3. Inspect memory and CPU error indicators.",
            "4. Review recent hardware changes.",
            "5. Follow minimum hardware configuration procedures.",
            "6. Escalate unresolved hardware failures."
        ],
        "Operating System will not boot": [
            "1. Check the boot error message.",
            "2. Verify the boot device is detected.",
            "3. Check BIOS boot order.",
            "4. Review storage and RAID controller status.",
            "5. Check for recent configuration changes.",
            "6. Escalate if the operating system still will not boot."
        ]
    },

    "Network Troubleshooting": {
        "No Network Connection": [
            "1. Check the Ethernet cable connection.",
            "2. Inspect NIC link lights.",
            "3. Run ipconfig to check network settings.",
            "4. Verify the IP address and subnet mask.",
            "5. Ping the default gateway.",
            "6. Check the switch port if necessary."
        ],
        "No IP Address": [
            "1. Open Command Prompt.",
            "2. Run ipconfig.",
            "3. Check whether the IP starts with 169.254.",
            "4. Verify the network cable connection.",
            "5. Check DHCP availability.",
            "6. Contact the network team if the issue continues."
        ],
        "DNS Problem": [
            "1. Check the computer's IP configuration.",
            "2. Run nslookup to test DNS resolution.",
            "3. Verify the configured DNS server.",
            "4. Test connectivity to the default gateway.",
            "5. Escalate unresolved DNS issues."
        ]
    }
}


# Main Window
window = tk.Tk()
window.title("Data Center Troubleshooting Assistant")
window.geometry("700x550")
window.configure(bg="#202b38")


# Heading
heading = tk.Label(
    window,
    text="DATA CENTER TROUBLESHOOTING ASSISTANT",
    font=("Arial", 16, "bold"),
    bg="#202b38",
    fg="white"
)
heading.pack(pady=15)


# Category 
tk.Label(
    window,
    text="Select Troubleshooting Category:",
    bg="#202b38",
    fg="white",
    font=("Arial", 11)
).pack()

category = ttk.Combobox(
    window,
    values=list(troubleshooting.keys()),
    state="readonly",
    width=35
)
category.pack(pady=10)
category.current(0)


# Problem Select
tk.Label(
    window,
    text="Select a Problem:",
    bg="#202b38",
    fg="white",
    font=("Arial", 11)
).pack()

problem = ttk.Combobox(
    window,
    state="readonly",
    width=35
)
problem.pack(pady=10)


# Display troubleshooting steps
def update_problems(event=None):
    selected_category = category.get()

    problems = list(troubleshooting[selected_category].keys())

    problem["values"] = problems
    problem.current(0)


def show_troubleshooting():
    selected_category = category.get()
    selected_problem = problem.get()

    if not selected_problem:
        return

    steps = troubleshooting[selected_category][selected_problem]

    output.delete("1.0", tk.END)

    output.insert(tk.END, selected_problem + "\n\n")

    for step in steps:
        output.insert(tk.END, step + "\n")


# Category change event
category.bind("<<ComboboxSelected>>", update_problems)


# Troubleshooting button
tk.Button(
    window,
    text="Start Troubleshooting",
    command=show_troubleshooting,
    bg="#2878b5",
    fg="white",
    font=("Arial", 11, "bold"),
    width=25
).pack(pady=15)


# Output area
output = tk.Text(
    window,
    height=13,
    width=75,
    font=("Arial", 10),
    wrap=tk.WORD
)
output.pack(padx=15, pady=10)


# Exit button
tk.Button(
    window,
    text="Exit",
    command=window.destroy,
    width=15
).pack(pady=10)


# Load initial problems
update_problems()

# Run application
window.mainloop()
