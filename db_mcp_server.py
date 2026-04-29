from mcp.server.fastmcp import FastMCP
from db_tools import read_products, insert_product, update_product

mcp = FastMCP("mysql-tools")

@mcp.tool()
def read_products_tool():
    return read_products()

@mcp.tool()
def insert_product_tool(product_name: str, category: str, price: float):
    return insert_product(product_name, category, price)

@mcp.tool()
def update_product_tool(product_id: int, product_name: str, category: str, price: float):
    return update_product(product_id, product_name, category, price)

if __name__ == "__main__":
    print("MCP SERVER STARTING...")
    mcp.run()