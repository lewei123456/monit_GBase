#!/usr/bin/python
# -*- coding: UTF-8 -*-

##---------------------------------------------------------------------------##
##Author:Zhao Wei
##Create time:2024-01-29
##Modify time:2026-07-23
##Description:View GBase8aMPP tasks and concurrency
##Platform:REHL CentOS 
##Python version:2.7
##Version 13.0
##---------------------------------------------------------------------------##


import sys
import os
import time
import datetime
import multiprocessing
import subprocess
import re
import base64
import signal

subprocess.call(['bash', '-c', 'source /home/gbase/.gbase_profile'])

def get_exe_dir():
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    else:
        return os.path.dirname(os.path.abspath(__file__))
con_file_path = get_exe_dir()
os.chdir(con_file_path)

#config_file = "ip.conf"
pass_config = "/home/gbase/gbase_config/gbaseconf.enc"

arg_num = 0
#encrypted_passwd = ''
#encrypted_user = ''

tout = 5
p_tout = 6

def init_pool_processes():
    """
    Each pool process will execute this as part of its
    initialization.
    """
    signal.signal(signal.SIGINT, signal.SIG_IGN)


def get_processlist(ip, port, user, passwd, index, lock):
    """获取集群任务"""
    start_time = 662659219.376419
    end_time = 662662809.961641
    node_num = index + 1
    try:
        exec_txt = "timeout -s SIGKILL " + str(tout) + "s gccli -u " + user + " -p" + passwd + " -h" + ip + " -P " + str(port) + " -e\"show processlist;\"|grep -vw Sleep|grep -iv processlist"
        #exec_txt = "gccli -ugbase -pgbase20110531 -h" + ip + " -P " + str(port) + " -e\"show processlist;\""
        start_time = time.time()
        output = str(subprocess.check_output(['bash', '-c', exec_txt], stderr = subprocess.STDOUT, bufsize=1048576), 'utf-8')
    except subprocess.CalledProcessError as e:
        output = e.output.decode()
        pass
    except KeyboardInterrupt:
        pass
    end_time = time.time()
    elap_time = end_time - start_time
    lock.acquire()
    print("------node" + str(node_num) + "  "  + ip + "------")
    if elap_time > tout or elap_time < -1:
        print("Execution exception, please check the server status!")
        print(output)
    else:
        print(output)
    lock.release()


def get_fullprocesslist(ip, port, user, passwd, index, lock):
    """获取集群任务"""
    start_time = 662659219.376419
    end_time = 662662809.961641
    node_num = index + 1
    try:
        exec_txt = "timeout -s SIGKILL " + str(tout) + "s gccli -u " + user + " -p" + passwd + " -h" + ip + " -P " + str(port) + " -e\"show full processlist;\"|grep -vw Sleep|grep -iv processlist"
        start_time = time.time()
        output = str(subprocess.check_output(['bash', '-c', exec_txt], stderr = subprocess.STDOUT, bufsize=1048576), 'utf-8')
    except subprocess.CalledProcessError as e:
        output = e.output.decode()
        pass
    except KeyboardInterrupt:
        pass
    end_time = time.time()
    elap_time = end_time - start_time
    lock.acquire()
    print("------node" + str(node_num) + "  "  + ip + "------")
    if elap_time > tout or elap_time < -1:
        print("Execution exception, please check the server status!")
        print(output)
    else:
        print(output)
    lock.release()


def search_keyword_processlist(ip, port, user, passwd, keyword, index, lock):
    """获取集群任务"""
    start_time = 662659219.376419
    end_time = 662662809.961641
    node_num = index + 1
    try:
        exec_txt = "timeout -s SIGKILL " + str(tout) + "s gccli -u " + user + " -p" + passwd + " -h" + ip + " -P " + str(port) + " -e\"show processlist;\"|grep -vw Sleep|grep -iv processlist| grep -iE " + "\"" + keyword + "\""
        #exec_txt = "gccli -ugbase -pgbase20110531 -h" + ip + " -P " + str(port) + " -e\"show processlist;\""
        start_time = time.time()
        output = str(subprocess.check_output(['bash', '-c', exec_txt], stderr = subprocess.STDOUT, bufsize=1048576), 'utf-8')
    except subprocess.CalledProcessError as e:
        output = e.output.decode()
        pass
    except KeyboardInterrupt:
        pass
    end_time = time.time()
    elap_time = end_time - start_time
    lock.acquire()
    print("------node" + str(node_num) + "  "  + ip + "------")
    if elap_time > tout or elap_time < -1:
        print("Execution exception, please check the server status!")
        print(output)
    else:
        print(output)
    lock.release()


def search_keyword_fullprocesslist(ip, port, user, passwd, keyword, index, lock):
    """获取集群任务"""
    start_time = 662659219.376419
    end_time = 662662809.961641
    node_num = index + 1
    try:
        exec_txt = "timeout -s SIGKILL " + str(tout) + "s gccli -u " + user + " -p" + passwd + " -h" + ip + " -P " + str(port) + " -e\"show full processlist;\"|grep -vw Sleep|grep -iv processlist| grep -iE " + "\"" + keyword + "\""
        #exec_txt = "gccli -ugbase -pgbase20110531 -h" + ip + " -P " + str(port) + " -e\"show processlist;\""
        start_time = time.time()
        output = str(subprocess.check_output(['bash', '-c', exec_txt], stderr = subprocess.STDOUT, bufsize=1048576), 'utf-8')
    except subprocess.CalledProcessError as e:
        output = e.output.decode()
        pass
    except KeyboardInterrupt:
        pass
    end_time = time.time()
    elap_time = end_time - start_time
    lock.acquire()
    print("------node" + str(node_num) + "  "  + ip + "------")
    if elap_time > tout or elap_time < -1:
        print("Execution exception, please check the server status!")
        print(output)
    else:
        print(output)
    lock.release()

def get_processlist_count(ip, port, user, passwd, index, lock, queue, queue_res):
    """获取集群任务"""
    start_time = 662659219.376419
    end_time = 662662809.961641
    node_num = index + 1
    try:
        exec_txt = "timeout -s SIGKILL " + str(tout) + "s gccli -u " + user + " -p" + passwd + " -h" + ip + " -P " + str(port) + " -e\"show processlist;\"|grep -vw Sleep|grep -ivE \"show processlist|event_scheduler\"|wc -l"
        #exec_txt = "gccli -ugbase -pgbase20110531 -h" + ip + " -P " + str(port) + " -e\"show processlist;\""
        start_time = time.time()
        output = str(subprocess.check_output(['bash', '-c', exec_txt], stderr = subprocess.STDOUT, bufsize=1048576), 'utf-8')
    except subprocess.CalledProcessError as e:
        output = e.output.decode()
        pass
    except KeyboardInterrupt:
        pass
    end_time = time.time()
    elap_time = end_time - start_time
    lock.acquire()
    header = "------node" + str(node_num) + "  "  + ip + "------"
    try:
        queue.put(header, timeout=p_tout)
        if elap_time > tout or elap_time < -1:
            err_me = "Execution exception, please check the server status!"
            queue.put(err_me, timeout=p_tout)
            queue.put(output, timeout=p_tout)
        else:
            queue.put(output, timeout=p_tout)
            qu_member = "node" + str(node_num) + "#" + ip + ":" + output.rstrip()
            queue_res.put(qu_member, timeout=p_tout)
    except KeyboardInterrupt:
        queue.close()
        queue_res.close()
        pass
    lock.release()

def get_processlist_keyword_count(ip, port, user, passwd, index, keyword, lock, queue, queue_res):
    """获取集群任务"""
    start_time = 662659219.376419
    end_time = 662662809.961641
    node_num = index + 1
    try:
        exec_txt = "timeout -s SIGKILL " + str(tout) + "s gccli -u " + user + " -p" + passwd + " -h" + ip + " -P " + str(port) + " -e\"show processlist;\"|grep -vw Sleep|grep -ivE \"show processlist|event_scheduler\"|grep -iE " + "\"" + keyword + "\"|wc -l"
        #exec_txt = "gccli -ugbase -pgbase20110531 -h" + ip + " -P " + str(port) + " -e\"show processlist;\""
        start_time = time.time()
        output = str(subprocess.check_output(['bash', '-c', exec_txt], stderr = subprocess.STDOUT, bufsize=1048576), 'utf-8')
    except subprocess.CalledProcessError as e:
        output = e.output.decode()
        pass
    except KeyboardInterrupt:
        pass
    end_time = time.time()
    elap_time = end_time - start_time
    lock.acquire()
    header = "------node" + str(node_num) + "  "  + ip + "------"
    try:
        queue.put(header, timeout=p_tout)
        if elap_time > tout or elap_time < -1:
            err_me = "Execution exception, please check the server status!"
            queue.put(err_me, timeout=p_tout)
            queue.put(output, timeout=p_tout)
        else:
            queue.put(output, timeout=p_tout)
            qu_member = "node" + str(node_num) + "#" + ip + ":" + output.rstrip()
            queue_res.put(qu_member, timeout=p_tout)
    except KeyboardInterrupt:
        queue.close()
        queue_res.close()
        pass
    lock.release()

def get_engine_express_status(ip, port, user, passwd, index, lock, queue):
    """获取引擎状态"""
    start_time = 662659219.376419
    end_time = 662662809.961641
    node_num = index + 1
    try:
        exec_txt = "timeout -s SIGKILL " + str(tout) + "s gccli -u " + user + " -p" + passwd + " -h" + ip + " -P " + str(port) + " -e\"show engine express status\G\""
        start_time = time.time()
        output = str(subprocess.check_output(['bash', '-c', exec_txt], stderr = subprocess.STDOUT, bufsize=5242880), 'utf-8')
    except subprocess.CalledProcessError as e:
        output = e.output.decode()
        pass
    except KeyboardInterrupt:
        pass
    end_time = time.time()
    elap_time = end_time - start_time
    lock.acquire()
    header = "------node" + str(node_num) + "  "  + ip + "------"
    try:
        queue.put(header, timeout=p_tout)
        if elap_time > tout or elap_time < -1:
            err_me = "Execution exception, please check the server status!"
            queue.put(err_me, timeout=p_tout)
            queue.put(output, timeout=p_tout)
        else:
            queue.put(output, timeout=p_tout)
    except KeyboardInterrupt:
        queue.close()
        pass
    #print("------node" + str(node_num) + "  "  + ip + "------")
    #if elap_time > tout or elap_time < -1:
    #    print("Execution exception, please check the server status!")
    #    print(output)
    #else:
    #    print(output)
    lock.release()


def get_coor_querytime_processlist(ip, port, user, passwd, symbol, querytime, index, lock, queue):
    """获取引擎状态"""
    start_time = 662659219.376419
    end_time = 662662809.961641
    node_num = index + 1
    try:
        exec_txt = "timeout -s SIGKILL " + str(tout) + "s gccli -u " + user + " -p" + passwd + " -h" + ip + " -P " + str(port) + " -e\"select ID,THREADID,USER,HOST,VC,DB,COMMAND,TIME,STATE,substring(INFO,1,300) as INFO from information_schema.PROCESSLIST where TIME" + symbol + querytime + " and COMMAND not in('Sleep','GNS','DTS') and user<>'system';\""
        #exec_txt = "gccli -ugbase -pgbase20110531 -h" + ip + " -P " + str(port) + " -e\"show processlist;\""
        start_time = time.time()
        output = str(subprocess.check_output(['bash', '-c', exec_txt], stderr = subprocess.STDOUT, bufsize=1048576), 'utf-8')
    except subprocess.CalledProcessError as e:
        output = e.output.decode()
        pass
    except KeyboardInterrupt:
        pass
    end_time = time.time()
    elap_time = end_time - start_time
    lock.acquire()
    print("------node" + str(node_num) + "  "  + ip + "------")
    if elap_time > tout or elap_time < -1:
        print("Execution exception, please check the server status!")
        print(output)
    else:
        print(output)
    lock.release()

def get_coorcontainsleep_querytime_processlist(ip, port, user, passwd, symbol, querytime, index, lock, queue):
    """获取引擎状态"""
    start_time = 662659219.376419
    end_time = 662662809.961641
    node_num = index + 1
    try:
        exec_txt = "timeout -s SIGKILL " + str(tout) + "s gccli -u " + user + " -p" + passwd + " -h" + ip + " -P " + str(port) + " -e\"select ID,THREADID,USER,HOST,VC,DB,COMMAND,TIME,STATE,substring(INFO,1,300) as INFO from information_schema.PROCESSLIST where TIME" + symbol + querytime + " and COMMAND not in('GNS','DTS') and user<>'system';\""
        #exec_txt = "gccli -ugbase -pgbase20110531 -h" + ip + " -P " + str(port) + " -e\"show processlist;\""
        start_time = time.time()
        output = str(subprocess.check_output(['bash', '-c', exec_txt], stderr = subprocess.STDOUT, bufsize=1048576), 'utf-8')
    except subprocess.CalledProcessError as e:
        output = e.output.decode()
        pass
    except KeyboardInterrupt:
        pass
    end_time = time.time()
    elap_time = end_time - start_time
    lock.acquire()
    print("------node" + str(node_num) + "  "  + ip + "------")
    if elap_time > tout or elap_time < -1:
        print("Execution exception, please check the server status!")
        print(output)
    else:
        print(output)
    lock.release()

def get_vc_querytime_processlist(ip, port, user, passwd, symbol, querytime, index, lock, queue):
    """获取引擎状态"""
    start_time = 662659219.376419
    end_time = 662662809.961641
    node_num = index + 1
    try:
        exec_txt = "timeout -s SIGKILL " + str(tout) + "s gccli -u " + user + " -p" + passwd + " -h" + ip + " -P " + str(port) + " -e\"select ID,THREADID,USER,HOST,DB,COMMAND,TIME,STATE,substring(INFO,1,300) as INFO from information_schema.PROCESSLIST where TIME" + symbol + querytime + " and COMMAND not in('Sleep','GNS','DTS') and user<>'system';\""
        #exec_txt = "gccli -ugbase -pgbase20110531 -h" + ip + " -P " + str(port) + " -e\"show processlist;\""
        start_time = time.time()
        output = str(subprocess.check_output(['bash', '-c', exec_txt], stderr = subprocess.STDOUT, bufsize=1048576), 'utf-8')
    except subprocess.CalledProcessError as e:
        output = e.output.decode()
        pass
    except KeyboardInterrupt:
        pass
    end_time = time.time()
    elap_time = end_time - start_time
    lock.acquire()
    print("------node" + str(node_num) + "  "  + ip + "------")
    if elap_time > tout or elap_time < -1:
        print("Execution exception, please check the server status!")
        print(output)
    else:
        print(output)
    lock.release()

def get_vccontainsleep_querytime_processlist(ip, port, user, passwd, symbol, querytime, index, lock, queue):
    """获取引擎状态"""
    start_time = 662659219.376419
    end_time = 662662809.961641
    node_num = index + 1
    try:
        exec_txt = "timeout -s SIGKILL " + str(tout) + "s gccli -u " + user + " -p" + passwd + " -h" + ip + " -P " + str(port) + " -e\"select ID,THREADID,USER,HOST,DB,COMMAND,TIME,STATE,substring(INFO,1,300) as INFO from information_schema.PROCESSLIST where TIME" + symbol + querytime + " and COMMAND not in('GNS','DTS') and user<>'system';\""
        #exec_txt = "gccli -ugbase -pgbase20110531 -h" + ip + " -P " + str(port) + " -e\"show processlist;\""
        start_time = time.time()
        output = str(subprocess.check_output(['bash', '-c', exec_txt], stderr = subprocess.STDOUT, bufsize=1048576), 'utf-8')
    except subprocess.CalledProcessError as e:
        output = e.output.decode()
        pass
    except KeyboardInterrupt:
        pass
    end_time = time.time()
    elap_time = end_time - start_time
    lock.acquire()
    print("------node" + str(node_num) + "  "  + ip + "------")
    if elap_time > tout or elap_time < -1:
        print("Execution exception, please check the server status!")
        print(output)
    else:
        print(output)
    lock.release()

def search_keyword_express_status(ip, port, user, passwd, keyword, index, lock, queue):
    """获取引擎状态"""
    start_time = 662659219.376419
    end_time = 662662809.961641
    node_num = index + 1
    try:
        exec_txt = "timeout -s SIGKILL " + str(tout) + "s gccli -u " + user + " -p" + passwd + " -h" + ip + " -P " + str(port) + " -e\"show engine express status\G\"| grep -iE " + "\"" + keyword + "\""
        #exec_txt = "gccli -ugbase -pgbase20110531 -h" + ip + " -P " + str(port) + " -e\"show processlist;\""
        start_time = time.time()
        output = str(subprocess.check_output(['bash', '-c', exec_txt], stderr = subprocess.STDOUT, bufsize=1048576), 'utf-8')
    except subprocess.CalledProcessError as e:
        output = e.output.decode()
        pass
    except KeyboardInterrupt:
        pass
    end_time = time.time()
    elap_time = end_time - start_time
    lock.acquire()
    print("------node" + str(node_num) + "  "  + ip + "------")
    if elap_time > tout or elap_time < -1:
        print("Execution exception, please check the server status!")
        print(output)
    else:
        print(output)
    lock.release()

def read_queue(queue, p_num):
    """读取队列"""
    num = 0
    while True:
        if queue.empty():
            break
        else:
            # print("xiaof fei qian: " + str(queue.qsize()))
            try:
                item = queue.get(timeout=tout)
                print(item)
                queue.task_done()
                # print("xiao fei 1: " + str(queue.qsize()))
            except KeyboardInterrupt:
                break
            if "------node" in item:
                num += 1
            if queue.empty() and num == p_num:
                break

def read_queue_res(queue, p_num):
    """读取队列"""
    num = 0
    valueres_dict = {}
    while True:
        if queue.empty():
            break
        else:
            # print("xiaof fei qian: " + str(queue.qsize()))
            try:
                item = queue.get(timeout=tout)
                parts = item.split(':')
                try:
                    value = int(parts[1])
                except ValueError:
                    value = 0
                valueres_dict[parts[0]] = value
                queue.task_done()
                # print("xiao fei 1: " + str(queue.qsize()))
            except KeyboardInterrupt:
                break
            if "node" in item:
                num += 1
            if queue.empty() and num == p_num:
                break
    return valueres_dict

def get_cooriplist():
    coor_list = ''
    output = ''
    exec_txt = "gcadmin showcluster c |grep -i coordinator |awk -F'|' '{print $3}' |awk '{print $1}'"
    try:
        coor_list = str(subprocess.check_output(['bash', '-c', exec_txt], stderr = subprocess.STDOUT), 'utf-8')
    except subprocess.CalledProcessError as e:
        output = e.output.decode()
    except KeyboardInterrupt:
        pass

        if output is None or output == '':
            pass
        else:
            print(output)
        coor_list = ''
    return coor_list


def get_nodeiplist(vcname):
    data_list = ''
    output = ''
    exec_txt = "gcadmin showcluster vc " + vcname  + " nrt |grep node |awk -F'|' '{print $3}' |awk '{print $1}' |grep -iv IpAddress"
    exec_txt_by = "gcadmin showcluster vc " + vcname  + " |grep node |awk -F'|' '{print $3}' |awk '{print $1}' |grep -iv IpAddress"
    try:
        data_list = str(subprocess.check_output(['bash', '-c', exec_txt], stderr = subprocess.STDOUT), 'utf-8')
    except subprocess.CalledProcessError as e:
        try:
            data_list = subprocess.check_output(['bash', '-c', exec_txt_by], stderr = subprocess.STDOUT)
        except subprocess.CalledProcessError as e:
            output = e.output.decode()
        except KeyboardInterrupt:
            pass
    except KeyboardInterrupt:
        pass

        if output is None or output == '':
            pass
        else:
            print(output)
        data_list = ''
    return data_list


def read_config():
    """读取配置文件"""
    list1 = []
    try:
        with open(os.path.join(con_file_path, config_file), mode='r') as f1:
            for line in f1:
                line = line.strip()
                list1.append(line)
            # list1 = f1.readlines()
        f1.close()

    except IOError:
        print('提示', '文件不存在！')
    except UnicodeDecodeError:
        print('提示', '请确认文件编码为utf-8！')
    except TypeError:
        print('提示', '数据对象错误！')
    return list1


def encryption(text):
    """加密"""
    encoded_bytes = text.encode('utf-8')
    base64_bytes = base64.b64encode(encoded_bytes)
    encrypted_text = str(base64_bytes.decode('utf-8'))
    return encrypted_text


def decrypt(encrypted_text):
    """解密"""
    decoded_bytes = base64.b64decode(encrypted_text)
    decrypted_text = str(decoded_bytes.decode('utf-8'))
    return decrypted_text


def get_gbaseuserpass():
    """获取数据库用户名密码"""
    exec_user = ''
    gbaseuser = ''
    exec_pass = ''
    gbasepass = ''
    exec_user_order = "cat " + pass_config + "|grep -w user|awk -F '=' '{print $2}'"
    try:
        exec_user = subprocess.check_output(['bash', '-c', exec_user_order], stderr = subprocess.STDOUT)
    except subprocess.CalledProcessError as e:
        pass
    if exec_user == "":
        print("Failed to retrieve database user!")
        sys.exit(2)
    gbaseuser_order = "dc -e " + exec_user.strip() + "P"
    gbaseuser = subprocess.check_output(['bash', '-c', gbaseuser_order], stderr = subprocess.STDOUT)
    try:
        gbaseuser = subprocess.check_output(['bash', '-c', gbaseuser_order], stderr = subprocess.STDOUT)
    except subprocess.CalledProcessError as e:
        print("Failed to retrieve database user!")
        sys.exit(3)

    exec_pass_order = "cat " + pass_config + "|grep -w password|awk -F '=' '{print $2}'"
    try:
        exec_pass = subprocess.check_output(['bash', '-c', exec_pass_order], stderr = subprocess.STDOUT)
    except subprocess.CalledProcessError as e:
        pass
    if exec_pass == "":
        print("Failed to retrieve user password!")
        sys.exit(2)
    gbasepass_order = "dc -e " + exec_pass.strip() + "P"
    try:
        gbasepass = subprocess.check_output(['bash', '-c', gbasepass_order], stderr = subprocess.STDOUT)
    except subprocess.CalledProcessError as e:
        print("Failed to retrieve user password!")
        sys.exit(3)
    return gbaseuser.strip(), gbasepass.strip()    
    
def get_gbaseuserpass_enc():
    """获取数据库用户名密码"""
    exec_user = ''
    gbaseuser = ''
    exec_pass = ''
    gbasepass = ''
    exec_user_order = "decgf_x86_64 " + pass_config + " db_u"
    #print(exec_user_order)
    try:
        exec_user = subprocess.check_output(['bash', '-c', exec_user_order], stderr = subprocess.STDOUT)
    except subprocess.CalledProcessError as e:
        pass
    if exec_user == "":
        print("Failed to retrieve database user!")
        sys.exit(2)
    gbaseuser_order = "dc -e " + str(exec_user.strip(), 'utf-8') + "P"
    gbaseuser = subprocess.check_output(['bash', '-c', gbaseuser_order], stderr = subprocess.STDOUT)
    try:
        gbaseuser = subprocess.check_output(['bash', '-c', gbaseuser_order], stderr = subprocess.STDOUT)
    except subprocess.CalledProcessError as e:
        print("Failed to retrieve database user!")
        sys.exit(3)

    exec_pass_order = "decgf_x86_64 " + pass_config + " db_p"
    try:
        exec_pass = subprocess.check_output(['bash', '-c', exec_pass_order], stderr = subprocess.STDOUT)
    except subprocess.CalledProcessError as e:
        pass
    if exec_pass == "":
        print("Failed to retrieve user password!")
        sys.exit(2)
    gbasepass_order = "dc -e " + str(exec_pass.strip(), 'utf-8') + "P"
    try:
        gbasepass = subprocess.check_output(['bash', '-c', gbasepass_order], stderr = subprocess.STDOUT)
    except subprocess.CalledProcessError as e:
        print("Failed to retrieve user password!")
        sys.exit(3)
    return str(gbaseuser.strip(), 'utf-8'), str(gbasepass.strip(), 'utf-8')

if __name__ == '__main__':
    # 获取命令行
    args = sys.argv
    # 获取传递的参数列表
    arguments = args[1:]
    #print(arguments)
    arg_num = len(arguments)
    port = 5258
    ip_list = []
    user_pass = []
    results = {}
    if arg_num == 0 or (arg_num == 1 and str(arguments[0]).lower() == '--help'):
        print("showps_v13 Note: Please ensure that gcadmin can be used normally! (python >=2.7 and <3.0; GBase8aMPP)")
        print("    Instructions for use:")
        print("        Get help information:                           ( python showps.py  OR  python showps.py --help )")
        print("        Get coor processlist:                           ( python showps.py [coor/coor:x-x] )")
        print("        Search for coor tasks based on keywords:        ( python showps.py [coor/coor:x-x] [ keyword/\"keyword1|keyword2|...\" ] )")
        print("        Get coor full processlist:                      ( python showps.py [coor/coor:x-x] full )")
        print("        Search for coor full tasks based on keywords:   ( python showps.py [coor/coor:x-x] full [ keyword/\"keyword1|keyword2|...\" ] )")
        print("        Get vc gnodes processlist:                      ( python showps.py [vcname/vcname:x-x] )")
        print("        Search for gnodes tasks based on keywords:      ( python showps.py [vcname/vcname:x-x] [ keyword/\"keyword1|keyword2|...\" ] )")
        print("        Get vc gnodes full processlist:                 ( python showps.py [vcname/vcname:x-x] full )")
        print("        Search for gnodes full tasks based on keywords: ( python showps.py [vcname/vcname:x-x] full [ keyword/\"keyword1|keyword2|...\" ] )")
        print("        Get the number of coor tasks:                   ( python showps.py [coor/coor:x-x] wcl )")
        print("        Get the number of gnodes tasks:                 ( python showps.py [vcname/vcname:x-x] wcl )")
        print("        Get the number of coor tasks on keywords:       ( python showps.py [coor/coor:x-x] [ keyword/\"keyword1|keyword2|...\" ] wcl )")
        print("        Get the number of gnodes tasks on keywords:     ( python showps.py [vcname/vcname:x-x] [ keyword/\"keyword1|keyword2|...\" ] wcl )")
        print("        Get coor engine express status:                 ( python showps.py [coor/coor:x-x] eng )")
        print("        Search for coor engine status on keywords:      ( python showps.py [coor/coor:x-x] eng [ keyword/\"keyword1|keyword2|...\" ] )")
        print("        Get vc engine express status:                   ( python showps.py [vcname/vcname:x-x] eng )")
        print("        Search for vc engine status on keywords:        ( python showps.py [vcname/vcname:x-x] eng [ keyword/\"keyword1|keyword2|...\" ] )")
        print("        Get coor processlist based on the query time:   ( python showps.py [coor/coor:x-x] ['>'/'>='/'<'/'<='] 0 )")
        print("        Get gnodes processlist based on the query time: ( python showps.py [vcname/vcname:x-x] ['>'/'>='/'<'/'<='] 0 )")
        print("        Get coor processlist contain sleep based on the query time:   ( python showps.py [coor/coor:x-x] sleep ['>'/'>='/'<'/'<='] 0 )")
        print("        Get gnodes processlist contain sleep based on the query time: ( python showps.py [vcname/vcname:x-x] sleep ['>'/'>='/'<'/'<='] 0 )")
        sys.exit(2)
    
    user_pass = get_gbaseuserpass_enc()
    gbase_user = user_pass[0]
    gbase_passwd = user_pass[1]
    #gbase_user = decrypt(encrypted_user)
    #gbase_passwd = decrypt(encrypted_passwd)

    coor_list = ''
    data_list = ''
    vcname = ''
    p_num = 1
    index = 0
    ip_start = 0
    ip_end = 1000

    queue = multiprocessing.Manager().Queue() # maxsize=200
    queue_res = multiprocessing.Manager().Queue()

    if ":" in str(arguments[0]).lower():
        n_type = str(arguments[0]).lower().split(":")[0]
        node_se = str(arguments[0]).lower().split(":")[1]
        if node_se != "" and "-" in node_se and len(node_se) >= 3:
            node_start = node_se.split("-")[0]
            node_end = node_se.split("-")[1]
            if node_start.isdigit():
                ip_start = int(node_start) - 1
            else:
                pass

            if node_end.isdigit():
                ip_end = int(node_end)
            else:
                pass
        else:
            pass
    else:
        pass

    #print(ip_start, ip_end)

    if arg_num == 1 and (str(arguments[0]).lower() == "coor" or str(arguments[0]).lower().split(":")[0] == "coor"):
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========coor  " + date_stmp + "=========")
        coor_list = get_cooriplist()
        if coor_list != '':  
            coor_list = re.sub(r'\n$', '', coor_list)
            coor_list = re.sub(r'^\n', '', coor_list)
            ip_list_all = coor_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(get_processlist, args=(ip, port, gbase_user, gbase_passwd, index ,lock))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()
        else:
            print("No coor node ip obtained!")
    elif arg_num == 1 and str(arguments[0]).lower() != "coor" and str(arguments[0]).lower().split(":")[0] != "coor":
        if ":" in str(arguments[0]).lower():
            vcname = str(arguments[0]).lower().split(":")[0]
        else:
            vcname = str(arguments[0]).lower()
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========" + vcname + "  " + date_stmp + "=========")
        port = 5050
        data_list = get_nodeiplist(vcname)
        if data_list != '':
            data_list = re.sub(r'\n$', '', data_list)
            ip_list_all = data_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(get_processlist, args=(ip, port, gbase_user, gbase_passwd, index, lock))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()
        else:
            print("No data node ip obtained! Please check the vc name is correct!")
    elif arg_num == 2 and (str(arguments[0]).lower() == "coor" or str(arguments[0]).lower().split(":")[0] == "coor") and str(arguments[1]).lower() == 'full':
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========coor full  " + date_stmp + "=========")
        coor_list = get_cooriplist()
        if coor_list != '':
            coor_list = re.sub(r'\n$', '', coor_list)
            coor_list = re.sub(r'^\n', '', coor_list)
            ip_list_all = coor_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(get_fullprocesslist, args=(ip, port, gbase_user, gbase_passwd, index, lock))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()
        else:
            print("No coor node ip obtained!")
    elif arg_num == 2 and (str(arguments[0]).lower() == "coor" or str(arguments[0]).lower().split(":")[0] == "coor") and str(arguments[1]).lower() == 'wcl':
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========coor count  " + date_stmp + "=========")
        coor_list = get_cooriplist()
        if coor_list != '':
            coor_list = re.sub(r'\n$', '', coor_list)
            coor_list = re.sub(r'^\n', '', coor_list)
            ip_list_all = coor_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(get_processlist_count, args=(ip, port, gbase_user, gbase_passwd, index, lock, queue, queue_res))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()

            read_queue(queue, p_num)
            results = read_queue_res(queue_res, p_num)

            try:
                max_value_item = max(results.items(), key=lambda item: item[1])
            except ValueError:
                sys.exit(2)
            max_key = max_value_item[0]
            max_value = max_value_item[1]
            min_value_item = min(results.items(), key=lambda item: item[1])
            min_key = min_value_item[0]
            min_value = min_value_item[1]
            sum_value = sum(results.values())
            max_text = "Max: " + max_key + "   " + str(max_value)
            min_text = "Min: " + min_key + "   " + str(min_value)
            sum_text = "Sum: " + str(sum_value)
            print(max_text)
            print(min_text)
            print(sum_text)
        else:
            print("No coor node ip obtained!")
    elif arg_num == 2 and (str(arguments[0]).lower() == "coor" or str(arguments[0]).lower().split(":")[0] == "coor") and str(arguments[1]).lower() == 'eng':
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========coor  engine express status  " + date_stmp + "=========")
        coor_list = get_cooriplist()
        if coor_list != '':
            coor_list = re.sub(r'\n$', '', coor_list)
            coor_list = re.sub(r'^\n', '', coor_list)
            ip_list_all = coor_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(get_engine_express_status, args=(ip, port, gbase_user, gbase_passwd, index, lock, queue))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()
        else:
            print("No coor node ip obtained!")
    elif  arg_num == 2 and (str(arguments[0]).lower() == "coor" or str(arguments[0]).lower().split(":")[0] == "coor") and str(arguments[1]).lower() != 'full' and str(arguments[1]).lower() != 'wcl' and str(arguments[1]).lower() != 'eng':
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========coor  " + date_stmp + "=========")
        coor_list = get_cooriplist()
        keyword = str(arguments[1]).lower()
        if coor_list != '':
            coor_list = re.sub(r'\n$', '', coor_list)
            coor_list = re.sub(r'^\n', '', coor_list)
            ip_list_all = coor_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(search_keyword_processlist, args=(ip, port, gbase_user, gbase_passwd, keyword, index, lock))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()
        else:
            print("No coor node ip obtained!")
    elif arg_num == 2 and str(arguments[0]).lower() != "coor" and str(arguments[0]).lower().split(":")[0] != "coor" and str(arguments[1]).lower() == 'full':
        if ":" in str(arguments[0]).lower():
            vcname = str(arguments[0]).lower().split(":")[0]
        else:
            vcname = str(arguments[0]).lower()
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========" + vcname + "   full  " + date_stmp + "=========")
        port = 5050
        data_list = get_nodeiplist(vcname)
        if data_list != '':
            data_list = re.sub(r'\n$', '', data_list)
            ip_list_all = data_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(get_fullprocesslist, args=(ip, port, gbase_user, gbase_passwd, index, lock))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()
        else:
            print("No data node ip obtained! Please check the vc name is correct!")
    elif arg_num == 2 and str(arguments[0]).lower() != "coor" and str(arguments[0]).lower().split(":")[0] != "coor" and str(arguments[1]).lower() == 'wcl':
        if ":" in str(arguments[0]).lower():
            vcname = str(arguments[0]).lower().split(":")[0]
        else:
            vcname = str(arguments[0]).lower()
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========" + vcname + "   count  " + date_stmp + "=========")
        port = 5050
        data_list = get_nodeiplist(vcname)
        if data_list != '':
            data_list = re.sub(r'\n$', '', data_list)
            ip_list_all = data_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    #key_in = index +1
                    #keyname = "node" + str(key_in) + "#" + ip
                    pool.apply_async(get_processlist_count, args=(ip, port, gbase_user, gbase_passwd, index, lock, queue, queue_res))    # 异步并行
                    #results[keyname] = result
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()
            
            read_queue(queue, p_num)
            results = read_queue_res(queue_res, p_num)

            try:
                max_value_item = max(results.items(), key=lambda item: item[1])
            except ValueError:
                sys.exit(2)
            max_key = max_value_item[0]
            max_value = max_value_item[1]
            min_value_item = min(results.items(), key=lambda item: item[1])
            min_key = min_value_item[0]
            min_value = min_value_item[1]
            sum_value = sum(results.values())
            max_text = "Max: " + max_key + "   " + str(max_value)
            min_text = "Min: " + min_key + "   " + str(min_value)
            sum_text = "Sum: " + str(sum_value)
            print(max_text)
            print(min_text)
            print(sum_text)
            #glo_dict = globals()
            #print(glo_dict)
        else:
            print("No data node ip obtained! Please check the vc name is correct!")
    elif arg_num == 2 and str(arguments[0]).lower() != "coor" and str(arguments[0]).lower().split(":")[0] != "coor" and str(arguments[1]).lower() == 'eng':
        if ":" in str(arguments[0]).lower():
            vcname = str(arguments[0]).lower().split(":")[0]
        else:
            vcname = str(arguments[0]).lower()
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========" + vcname + "   engine express status  " + date_stmp + "=========")
        port = 5050
        data_list = get_nodeiplist(vcname)
        if data_list != '':
            data_list = re.sub(r'\n$', '', data_list)
            ip_list_all = data_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(get_engine_express_status, args=(ip, port, gbase_user, gbase_passwd, index, lock, queue))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                #time.sleep(2)

                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()
            read_queue(queue, p_num)
        else:
            print("No data node ip obtained! Please check the vc name is correct!")
    elif arg_num == 2 and str(arguments[0]).lower() != "coor" and str(arguments[0]).lower().split(":")[0] != "coor" and str(arguments[1]).lower() != 'full' and str(arguments[1]).lower() != 'wcl' and str(arguments[1]).lower() != 'eng':
        if ":" in str(arguments[0]).lower():
            vcname = str(arguments[0]).lower().split(":")[0]
        else:
            vcname = str(arguments[0]).lower()
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========" + vcname + "  " + date_stmp + "=========")
        port = 5050
        keyword = str(arguments[1]).lower()
        data_list = get_nodeiplist(vcname)
        if data_list != '':
            data_list = re.sub(r'\n$', '', data_list)
            ip_list_all = data_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(search_keyword_processlist, args=(ip, port, gbase_user, gbase_passwd, keyword, index, lock))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()
        else:
            print("No data node ip obtained! Please check the vc name is correct!")
    elif arg_num == 3 and (str(arguments[0]).lower() == "coor" or str(arguments[0]).lower().split(":")[0] == "coor") and str(arguments[1]).lower() == 'full':
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========coor full  " + date_stmp + "=========")
        coor_list = get_cooriplist()
        keyword = str(arguments[2]).lower()
        if coor_list != '':
            coor_list = re.sub(r'\n$', '', coor_list)
            coor_list = re.sub(r'^\n', '', coor_list)
            ip_list_all = coor_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(search_keyword_fullprocesslist, args=(ip, port, gbase_user, gbase_passwd, keyword, index, lock))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()
        else:
            print("No coor node ip obtained!")
    elif arg_num == 3 and (str(arguments[0]).lower() == "coor" or str(arguments[0]).lower().split(":")[0] == "coor") and str(arguments[2]).lower() == 'wcl':
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        keyword = str(arguments[1]).lower()
        print("========coor " + keyword  + " count  " + date_stmp + "=========")
        coor_list = get_cooriplist()
        if coor_list != '':
            coor_list = re.sub(r'\n$', '', coor_list)
            coor_list = re.sub(r'^\n', '', coor_list)
            ip_list_all = coor_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(get_processlist_keyword_count, args=(ip, port, gbase_user, gbase_passwd, index, keyword, lock, queue, queue_res))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()

            read_queue(queue, p_num)
            results = read_queue_res(queue_res, p_num)

            try:
                max_value_item = max(results.items(), key=lambda item: item[1])
            except ValueError:
                sys.exit(2)
            max_key = max_value_item[0]
            max_value = max_value_item[1]
            min_value_item = min(results.items(), key=lambda item: item[1])
            min_key = min_value_item[0]
            min_value = min_value_item[1]
            sum_value = sum(results.values())
            max_text = "Max: " + max_key + "   " + str(max_value)
            min_text = "Min: " + min_key + "   " + str(min_value)
            sum_text = "Sum: " + str(sum_value)
            print(max_text)
            print(min_text)
            print(sum_text)
        else:
            print("No coor node ip obtained!")
    elif arg_num == 3 and str(arguments[0]).lower() != "coor" and str(arguments[0]).lower().split(":")[0] != "coor" and str(arguments[2]).lower() == 'wcl':
        if ":" in str(arguments[0]).lower():
            vcname = str(arguments[0]).lower().split(":")[0]
        else:
            vcname = str(arguments[0]).lower()
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        keyword = str(arguments[1]).lower()
        print("========" + vcname + " " + keyword  + " count " + date_stmp + "=========")
        port = 5050
        data_list = get_nodeiplist(vcname)
        if data_list != '':
            data_list = re.sub(r'\n$', '', data_list)
            ip_list_all = data_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    #key_in = index +1
                    #keyname = "node" + str(key_in) + "#" + ip
                    pool.apply_async(get_processlist_keyword_count, args=(ip, port, gbase_user, gbase_passwd, index, keyword, lock, queue, queue_res))    # 异步并行
                    #results[keyname] = result
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()

            read_queue(queue, p_num)
            results = read_queue_res(queue_res, p_num)

            try:
                max_value_item = max(results.items(), key=lambda item: item[1])
            except ValueError:
                sys.exit(2)
            max_key = max_value_item[0]
            max_value = max_value_item[1]
            min_value_item = min(results.items(), key=lambda item: item[1])
            min_key = min_value_item[0]
            min_value = min_value_item[1]
            sum_value = sum(results.values())
            max_text = "Max: " + max_key + "   " + str(max_value)
            min_text = "Min: " + min_key + "   " + str(min_value)
            sum_text = "Sum: " + str(sum_value)
            print(max_text)
            print(min_text)
            print(sum_text)
            #glo_dict = globals()
            #print(glo_dict)
        else:
            print("No data node ip obtained! Please check the vc name is correct!")
    elif arg_num == 3 and (str(arguments[0]).lower() == "coor" or str(arguments[0]).lower().split(":")[0] == "coor") and str(arguments[1]).lower() == 'eng':
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========coor  engine express status" + date_stmp + "=========")
        coor_list = get_cooriplist()
        keyword = str(arguments[2]).lower()
        if coor_list != '':
            coor_list = re.sub(r'\n$', '', coor_list)
            coor_list = re.sub(r'^\n', '', coor_list)
            ip_list_all = coor_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(search_keyword_express_status, args=(ip, port, gbase_user, gbase_passwd, keyword, index, lock, queue))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()
        else:
            print("No coor node ip obtained!")
    elif arg_num == 3 and str(arguments[0]).lower() != "coor" and str(arguments[0]).lower().split(":")[0] != "coor" and str(arguments[1]).lower() == 'full':
        if ":" in str(arguments[0]).lower():
            vcname = str(arguments[0]).lower().split(":")[0]
        else:
            vcname = str(arguments[0]).lower()
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========" + vcname + " full " + "  " + date_stmp + "=========")
        port = 5050
        keyword = str(arguments[2]).lower()
        data_list = get_nodeiplist(vcname)
        if data_list != '':
            data_list = re.sub(r'\n$', '', data_list)
            ip_list_all = data_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(search_keyword_fullprocesslist, args=(ip, port, gbase_user, gbase_passwd, keyword, index, lock))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()
        else:
            print("No data node ip obtained! Please check the vc name is correct!")
    elif arg_num == 3 and str(arguments[0]).lower() != "coor" and str(arguments[0]).lower().split(":")[0] != "coor" and str(arguments[1]).lower() == 'eng':
        if ":" in str(arguments[0]).lower():
            vcname = str(arguments[0]).lower().split(":")[0]
        else:
            vcname = str(arguments[0]).lower()
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========" + vcname + "  engine express status" + "  " + date_stmp + "=========")
        port = 5050
        keyword = str(arguments[2]).lower()
        data_list = get_nodeiplist(vcname)
        if data_list != '':
            data_list = re.sub(r'\n$', '', data_list)
            ip_list_all = data_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(search_keyword_express_status, args=(ip, port, gbase_user, gbase_passwd, keyword, index, lock, queue))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()
        else:
            print("No data node ip obtained! Please check the vc name is correct!")
    elif arg_num == 3 and (str(arguments[0]).lower() == "coor" or str(arguments[0]).lower().split(":")[0] == "coor") and (str(arguments[1]) == ">" or str(arguments[1]) == ">=" or str(arguments[1]) == "<" or str(arguments[1]) == "<=") and str(arguments[2]).lower() != 'wcl':
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========coor querytime " + str(arguments[1]) + " " + str(arguments[2]) + "s   "  + date_stmp + "=========")
        coor_list = get_cooriplist()
        querytime = str(arguments[2])
        symbol = str(arguments[1])
        if querytime.isdigit():
            try:
                int(querytime)
            except ValueError:
                print("Please enter an integer querytime")
                sys.exit()
        else:
            print("Please enter an integer querytime")
            sys.exit()
        if coor_list != '':
            coor_list = re.sub(r'\n$', '', coor_list)
            coor_list = re.sub(r'^\n', '', coor_list)
            ip_list_all = coor_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(get_coor_querytime_processlist, args=(ip, port, gbase_user, gbase_passwd, symbol, querytime, index, lock, queue))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()
        else:
            print("No coor node ip obtained!")
    elif arg_num == 3 and str(arguments[0]).lower() != "coor" and str(arguments[0]).lower().split(":")[0] != "coor" and (str(arguments[1]) == ">" or str(arguments[1]) == ">=" or str(arguments[1]) == "<" or str(arguments[1]) == "<=") and str(arguments[2]).lower() != 'wcl':
        if ":" in str(arguments[0]).lower():
            vcname = str(arguments[0]).lower().split(":")[0]
        else:
            vcname = str(arguments[0]).lower()
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========" + vcname + " querytime " + str(arguments[1]) + " " + str(arguments[2]) + "s   "  + date_stmp + "=========")
        port = 5050
        querytime = str(arguments[2])
        symbol = str(arguments[1])
        if querytime.isdigit():
            try:
                int(querytime)
            except ValueError:
                print("Please enter an integer querytime")
                sys.exit()
        else:
            print("Please enter an integer querytime")
            sys.exit()
        data_list = get_nodeiplist(vcname)
        if data_list != '':
            data_list = re.sub(r'\n$', '', data_list)
            ip_list_all = data_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(get_vc_querytime_processlist, args=(ip, port, gbase_user, gbase_passwd, symbol, querytime, index, lock, queue))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()
        else:
            print("No data node ip obtained! Please check the vc name is correct!")
    elif arg_num == 4 and (str(arguments[0]).lower() == "coor" or str(arguments[0]).lower().split(":")[0] == "coor") and str(arguments[1]).lower() == "sleep" and (str(arguments[2]) == ">" or str(arguments[2]) == ">=" or str(arguments[2]) == "<" or str(arguments[2]) == "<="):
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========coor contain sleep querytime " + str(arguments[2]) + " " + str(arguments[3]) + "s   "  + date_stmp + "=========")
        coor_list = get_cooriplist()
        querytime = str(arguments[3])
        symbol = str(arguments[2])
        if querytime.isdigit():
            try:
                int(querytime)
            except ValueError:
                print("Please enter an integer querytime")
                sys.exit()
        else:
            print("Please enter an integer querytime")
            sys.exit()
        if coor_list != '':
            coor_list = re.sub(r'\n$', '', coor_list)
            coor_list = re.sub(r'^\n', '', coor_list)
            ip_list_all = coor_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(get_coorcontainsleep_querytime_processlist, args=(ip, port, gbase_user, gbase_passwd, symbol, querytime, index, lock, queue))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()
        else:
            print("No coor node ip obtained!")
    elif arg_num == 4 and str(arguments[0]).lower() != "coor" and str(arguments[0]).lower().split(":")[0] != "coor" and  str(arguments[1]) == "sleep" and (str(arguments[2]) == ">" or str(arguments[2]) == ">=" or str(arguments[2]) == "<" or str(arguments[2]) == "<="):
        if ":" in str(arguments[0]).lower():
            vcname = str(arguments[0]).lower().split(":")[0]
        else:
            vcname = str(arguments[0]).lower()
        date_stmp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("========" + vcname + " contain sleep querytime " + str(arguments[2]) + " " + str(arguments[3]) + "s   "  + date_stmp + "=========")
        port = 5050
        querytime = str(arguments[3])
        symbol = str(arguments[2])
        if querytime.isdigit():
            try:
                int(querytime)
            except ValueError:
                print("Please enter an integer querytime")
                sys.exit()
        else:
            print("Please enter an integer querytime")
            sys.exit()
        data_list = get_nodeiplist(vcname)
        if data_list != '':
            data_list = re.sub(r'\n$', '', data_list)
            ip_list_all = data_list.strip().split('\n')
            ip_list = ip_list_all[int(ip_start):int(ip_end)]
            if ip_list:
                p_num = len(ip_list)
            else:
                pass
            pool = multiprocessing.Pool(p_num, initializer=init_pool_processes)
            manger = multiprocessing.Manager()
            lock = manger.Lock()
            try:
                for ip in ip_list:
                    index = ip_list_all.index(ip)
                    pool.apply_async(get_vccontainsleep_querytime_processlist, args=(ip, port, gbase_user, gbase_passwd, symbol, querytime, index, lock, queue))    # 异步并行
                    # pool.apply(get_processlist, args=(ip, port, lock))   # 同步串行
                pool.close()
                pool.join()
            except KeyboardInterrupt:
                pool.terminate()
                pool.join()
        else:
            print("No data node ip obtained! Please check the vc name is correct!")
    else:
        print("Please execute 'python showps.py' view specific usage!")
        sys.exit(3)
    print("=============END")


