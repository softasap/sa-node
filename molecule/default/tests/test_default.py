import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_node_binary(host):
    node = host.run('node --version')
    assert node.rc == 0
    assert node.stdout.strip().startswith('v')


def test_npm_binary(host):
    npm = host.run('npm --version')
    assert npm.rc == 0
    assert npm.stdout.strip()[0].isdigit()
