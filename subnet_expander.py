#!/usr/bin/python3 
import ipaddress
import sys

def subnet_expander(fin, fout):
    for line in fin:
        try:
            subnet=ipaddress.IPv4Network(line.strip())
        except ValueError as err:
            print(err, file=sys.stderr)
        print(
            '\n'.join(
                str(h)
                for h in subnet.hosts()
            ), file=fout
        )


if __name__=='__main__':
    from argparse import ArgumentParser, FileType

    argparser = ArgumentParser('expand a list of subnets into its component hosts')
    argparser.add_argument('subnet_list', nargs='?', default='-', type=FileType('r'), help='list of subnets to expand')
    argparser.add_argument('-o', '--output', default='-', type=FileType('w'), help='file to write to, default stdout')

    clargs = argparser.parse_args()

    subnet_expander(clargs.subnet_list, clargs.output)
