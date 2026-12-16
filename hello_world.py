# { "Depends": "py-genlayer:kzybg95xign21dw72m7hyg0maaap04n4nx55j9yt6fkdqxtz6bz6" }

# NOTE: Depends comment must be first line, always a single line, and must have
#       version and hash specified

# This import brings `gl` and `genlayer.types` brings type aliases into scope.
from genlayer import *


# You need to inherit from gl.Contract to declare a contract. There can be only one class that extends it.
# `__init__` is called when the contract is deployed.
class HelloWorld(gl.Contract):
    # Storage fields are declared as class annotations. `str` is allowed.
    # `bool`, `float`, `bytes`, and `None` are allowed too.
    # `int` is not supported in future 'bigint' int alias will be introduced.
    # `list` and `dict` are supported too, but we try to be user friendly,
    # and only allow `TreeMap`, `DynArray`, and `VecDB` to be stored.
    # There is also `u8`, `u16`, `u32`, `u64`, `u128`, `u256`, `i8`, `i16`,
    # `i32`, `i64`, `i128`, `i256`, `f32`, `f64`, `Address`, and more.
    storage: str

    # Constructor arguments are passed at deployment time.
    # Storage fields can be initialized here.
    def __init__(self, initial_str_storage: str):
        self.storage = initial_str_storage

    # Methods can be public or private.
    # Public methods are marked with `@gl.public.view` or `@gl.public.write`.
    # View methods are read-only and do not change the state.
    # Write methods can change the state.
    # Methods can take arguments and return values.
    @gl.public.view
    def get_storage(self) -> str:
        return self.storage

    @gl.public.write
    def update_storage(self, new_storage: str) -> None:
        self.storage = new_storage
