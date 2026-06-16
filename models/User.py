from datetime import datetime
from typing import Optional

from sqlalchemy import Integer, String, Index, TEXT, ForeignKey, DateTime, Column
from sqlalchemy.orm import Mapped, mapped_column

from models.Base import Base

'''
-- 用户表
CREATE TABLE IF NOT EXISTS `user` (
  `id` INT UNSIGNED NOT NULL AUTO_INCREMENT COMMENT '用户ID',
  `username` VARCHAR(50) NOT NULL COMMENT '用户名',
  `password` VARCHAR(255) NOT NULL COMMENT '密码（加密存储）',
  `nickname` VARCHAR(50) NULL DEFAULT NULL COMMENT '昵称',
  `avatar` VARCHAR(255) NULL DEFAULT NULL COMMENT '头像URL',
  `gender` ENUM('male', 'female', 'unknown') NULL DEFAULT 'unknown' COMMENT '性别',
  `bio` VARCHAR(500) NULL DEFAULT NULL COMMENT '个人简介',
  `phone` VARCHAR(20) NULL DEFAULT NULL COMMENT '手机号',
  `created_at` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  UNIQUE INDEX `username_UNIQUE` (`username` ASC),
  UNIQUE INDEX `phone_UNIQUE` (`phone` ASC)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户信息表';
'''

class User(Base):
    __tablename__ = 'user'

    __table_args__ = (
        Index('username_UNIQUE', 'username', unique=True),
        Index('phone_UNIQUE', 'phone', unique=True),
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), nullable=True)
    password = Column(String(255), nullable=True)
    nickname = Column(String(50), nullable=False)
    avatar = Column(String(255), nullable=False)
    gender = Column(String(50), nullable=False)
    bio = Column(String(500), nullable=False)
    phone = Column(String(20), nullable=False)
