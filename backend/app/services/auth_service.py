from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserRegister, UserLogin, UserOut, Token
from app.utils.security import hash_password, verify_password, create_access_token


def register(db: Session, data: UserRegister) -> Token:
    """用户注册"""
    # 检查用户名是否已存在
    existing = db.query(User).filter(User.username == data.username).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="用户名已存在")

    # 创建用户
    user = User(
        username=data.username,
        hashed_password=hash_password(data.password),
        name=data.name,
        phone=data.phone,
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    # 生成 Token
    token = create_access_token({"sub": str(user.id)})
    return Token(access_token=token, user=UserOut.model_validate(user))


def login(db: Session, data: UserLogin) -> Token:
    """用户登录"""
    print(f"[后端收到登录请求] 用户名: {data.username}, 密码: {data.password}")
    
    user = db.query(User).filter(User.username == data.username).first()
    print(f"[数据库查询结果] 找到用户: {user is not None}")
    if user:
        print(f"[用户信息] id={user.id}, username={user.username}, hashed_password={user.hashed_password[:20]}...")
    
    if not user or not verify_password(data.password, user.hashed_password):
        print("[登录失败] 用户名不存在或密码错误")
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="用户名或密码错误")
    
    print("[登录成功] 正在生成 token...")
    token = create_access_token({"sub": str(user.id)})
    return Token(access_token=token, user=UserOut.model_validate(user))
