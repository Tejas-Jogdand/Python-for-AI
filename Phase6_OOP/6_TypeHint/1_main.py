# Python type hint	    Meaning
# int	                Integer
# float	                Decimal number
# str	                String
# bool	                Boolean
# list[str]	            List of strings
# dict[str, int]	    Dictionary with string keys and integer values
# tuple[int, str]	    Tuple with an integer and string
# set[int]	            Set of integers


def get_messages() -> list[dict[str, str]]:

    messages = [
        {
            "role": "user",
            "content": "Explain Agentic AI"
        }
    ]

    return messages