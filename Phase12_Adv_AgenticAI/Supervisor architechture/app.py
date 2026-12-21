from graph import app


def main():

    result = app.invoke({
    "task": "Create a campaign for a new fitness app",
    "research": "",
    "draft": "",
    "review": "",
    "revision_count": 0,
    "next": ""
    })

    print(result["draft"])
    print(result["review"])
    print(result["revision_count"])


if __name__ == "__main__":
    main()