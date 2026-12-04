#!/usr/bin/env python3

from os import environ
from platform import system
from setuptools import setup, Extension
from subprocess import check_output

if system() == "Linux":
    extra_compile_args = [
        "-std=c++23",
        "-flto",
        "-O2",
        "-fomit-frame-pointer",
        "-fPIC",
        "-ggdb1",
        "-pipe",
        "-D_FORTIFY_SOURCE=2",
        "-fstack-protector-strong",
        "--param=ssp-buffer-size=8",
        "-isystem",
        "tidy-html5/include/",
    ]
    extra_link_args = [
        *extra_compile_args,
        "tidy-html5/build/cmake/libtidy.a",
        "-fPIC",
        "-Wl,-zrelro,-znow,-zcombreloc,-znocommon,-znoexecstack",
    ]
else:
    # OSX or Windows
    extra_compile_args = [
        "-std=c++23",
        "-flto",
        "-O2",
        "-fomit-frame-pointer",
        "-fPIC",
        "-ggdb1",
        "-pipe",
        "-D_FORTIFY_SOURCE=2",
        "-fstack-protector-strong",
        "--param=ssp-buffer-size=8",
        "-isystem",
        "tidy-html5/include/",
    ]
    extra_link_args = [
        *extra_compile_args,
        "tidy-html5/build/cmake/libtidy.a",
        "-fPIC",
    ]

if system() == "Windows":
    # I cannot get cibuildwheel to accept my CC + CXX overrides. :(
    # So monkey patching it is ...

    for line in check_output(["make", "export-environ"]).decode("UTF-8").splitlines():
        key, value = line.split("=", 1)
        environ[key] = value

    import distutils.command.build_ext

    def customize_compiler(compiler):
        compiler_settings = [
            environ["CXX"],
            "-m64",
            "-Wall",
            "-Wno-unused-result",
            "-Wformat",
            "-Werror=format-security",
            "-Wdate-time",
            "-O2",
            "-g",
            "-fwrapv",
            "-fstack-protector-strong",
            "-DNDEBUG",
            "-D_FORTIFY_SOURCE=2",
            "-DMS_WIN64",  # https://github.com/cython/cython/issues/3405#issuecomment-596975159
        ]

        compiler.preprocessor = [
            environ["CXX"],
            "-m64",
            "-E",
            "-Wdate-time",
            "-D_FORTIFY_SOURCE=2",
        ]
        compiler.compiler = [*compiler_settings]
        compiler.compiler_cxx = [*compiler_settings]
        compiler.compiler_so = [*compiler_settings, "-fPIC"]
        compiler.linker_so = [*compiler_settings, "-shared"]
        compiler.linker_exe = [*compiler_settings, "-fPIC"]
        compiler.archiver = [environ["AR"], environ["ARFLAGS"]]
        compiler.ranlib = [environ["RANLIB"]]

    class build_ext(distutils.command.build_ext.build_ext):
        def run(self):
            self.compiler = "unix"
            return super().run()

        def build_extensions(self):
            print("self.compiler", repr(vars(self.compiler)))
            return super().build_extensions()

    distutils.command.build_ext.customize_compiler = customize_compiler
    distutils.command.build_ext.build_ext = build_ext


setup(
    ext_modules=[
        Extension(
            "_pytidyhtml5",
            sources=["_pytidyhtml5.pyx"],
            include_dirs=["lib"],
            extra_compile_args=extra_compile_args,
            extra_link_args=extra_link_args,
            language="c++",
        )
    ],
)
