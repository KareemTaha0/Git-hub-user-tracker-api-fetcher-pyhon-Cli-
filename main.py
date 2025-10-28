import requests
from tabulate import tabulate

# Base URL for the GitHub API
BASE_URL = "https://api.github.com/users/"

# This function fetches user profile information from GitHub's API.
def get_user_info(username):
    """Fetch user data from GitHub API"""
    try:
        response = requests.get(BASE_URL + username)
        response.raise_for_status()  # Raise an error if the request fails
        return response.json()       # Return the response as a dictionary
    except requests.exceptions.RequestException as e:
        print("Error fetching user info:", e)
        return None

# This function fetches a list of repositories belonging to a given user.
def get_user_repos(username):
    """Fetch user repositories from GitHub API"""
    try:
        response = requests.get(BASE_URL + username + "/repos")
        response.raise_for_status()  # Raise an error if something goes wrong
        return response.json()
    except requests.exceptions.RequestException as e:
        print("Error fetching repos:", e)
        return []

# This function displays basic information about a GitHub user.
def display_user_info(user):
    """Display basic user profile data"""
    print("\nGitHub Profile Info:")
    print(f"Name: {user.get('name', 'N/A')}")
    print(f"Username: {user.get('login', 'N/A')}")
    print(f"Bio: {user.get('bio', 'N/A')}")
    print(f"Public Repos: {user.get('public_repos', 0)}")
    print(f"Followers: {user.get('followers', 0)}")
    print(f"Following: {user.get('following', 0)}")
    print(f"Location: {user.get('location', 'N/A')}")
    print(f"Profile URL: {user.get('html_url', 'N/A')}\n")

# This function displays the user's repositories in a table format.
def display_repos(repos):
    """Display user repositories as a table"""
    if not repos:
        print("No repositories found for this user.")
        return

    print("Repositories:")
    table = []
    for repo in repos[:5]:  # Only show the top 5 repositories
        table.append([repo["name"], repo["stargazers_count"], repo["language"] or "N/A"])
    print(tabulate(table, headers=["Repo Name", "Stars", "Language"], tablefmt="github"))

# The main function handles user input and controls the flow of the program.
def main():
    """Main function to run the GitHub User Tracker"""
    print("GitHub User Tracker CLI")
    print("Type 'exit' to quit.\n")

    while True:
        # Ask the user for a GitHub username
        username = input("Enter a GitHub username: ").strip()

        # Exit condition
        if username.lower() == "exit":
            print("Goodbye!")
            break

        # Handle empty input
        if not username:
            print("Please enter a valid GitHub username.")
            continue

        # Fetch user data from the API
        user = get_user_info(username)
        if not user:
            print("Could not find user. Please check the username and try again.\n")
            continue

        # Display profile info
        display_user_info(user)

        # Fetch and display repositories
        repos = get_user_repos(username)
        display_repos(repos)

        print("\n" + "=" * 50 + "\n")

# Run the main function when the script is executed directly
if __name__ == "__main__":
    main()
