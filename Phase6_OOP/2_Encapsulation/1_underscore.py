#single underscore
# class AIAssistant:

#     def __init__(self, api_key):
#         self._api_key = api_key   #tells coder that it should be avoided to use outside this class

# obj = AIAssistant("afdasdf")
# print(obj._api_key)


#double single underscore 
class AIAssistant:

    def __init__(self, api_key):
        self.__api_key = api_key   #private varible & does the name mangling i.e _ClassName__variableName
                                   
obj = AIAssistant("afdasdf")
# print(obj._api_key)                #throws error. Tip: use getter setter to access/modify class private variable
print(obj._AIAssistant__api_key)     # can be accessed via mangled name i.e object._ClassName__variableName