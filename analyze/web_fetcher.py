import requests
from typing import Optional, Dict, Any
import sys


def fetch_webpage(url: str,
                 timeout: int = 30,
                 headers: Optional[Dict[str, str]] = None,
                 allow_redirects: bool = True) -> Dict[str, Any]:
    """
    获取指定URL的网页内容

    Args:
        url: 要获取的网页URL
        timeout: 请求超时时间（秒），默认30秒
        headers: 自定义请求头，默认使用常见的浏览器请求头
        allow_redirects: 是否允许重定向，默认为True

    Returns:
        包含以下信息的字典：
        - success: 请求是否成功
        - status_code: HTTP状态码
        - content: 网页内容（文本格式）
        - headers: 响应头
        - url: 最终访问的URL（可能经过重定向）
        - encoding: 内容编码
        - error: 错误信息（如果失败）
    """
    # 默认请求头，模拟浏览器访问
    default_headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    # 合并自定义请求头
    if headers:
        default_headers.update(headers)

    result = {
        'success': False,
        'status_code': None,
        'content': None,
        'headers': None,
        'url': None,
        'encoding': None,
        'error': None
    }

    try:
        # 发送GET请求
        response = requests.get(
            url,
            headers=default_headers,
            timeout=timeout,
            allow_redirects=allow_redirects
        )

        # 更新结果信息
        result['success'] = True
        result['status_code'] = response.status_code
        result['headers'] = dict(response.headers)
        result['url'] = response.url
        result['encoding'] = response.encoding

        # 尝试以最佳编码获取内容
        if response.encoding:
            result['content'] = response.text
        else:
            # 如果没有编码信息，尝试UTF-8
            result['content'] = response.content.decode('utf-8', errors='ignore')

    except requests.exceptions.Timeout:
        result['error'] = f"请求超时（超过 {timeout} 秒）"
    except requests.exceptions.ConnectionError:
        result['error'] = "网络连接错误"
    except requests.exceptions.TooManyRedirects:
        result['error'] = "重定向次数过多"
    except requests.exceptions.RequestException as e:
        result['error'] = f"请求异常: {str(e)}"
    except Exception as e:
        result['error'] = f"未知错误: {str(e)}"

    return result


def main():
    """
    命令行使用示例
    """
    if len(sys.argv) < 2:
        print("使用方法: python3 web_fetcher.py <URL>")
        print("示例: python3 web_fetcher.py https://www.example.com")
        return

    url = sys.argv[1]

    print(f"正在获取网页内容: {url}")
    print("-" * 50)

    result = fetch_webpage(url)

    if result['success']:
        print(f"✓ 请求成功")
        print(f"状态码: {result['status_code']}")
        print(f"最终URL: {result['url']}")
        print(f"编码: {result['encoding']}")
        print("\n" + "=" * 50)
        print("网页内容:")
        print("=" * 50)
        print(result['content'])
    else:
        print(f"✗ 请求失败: {result['error']}")


if __name__ == "__main__":
    main()