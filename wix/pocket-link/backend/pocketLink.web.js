// バックエンド：backend/pocketLink.web.js
// アップロードしたファイル（wix:document://...）を、リンクとして開ける https の URL に変える

import { Permissions, webMethod } from 'wix-web-module';
import { mediaManager } from 'wix-media-backend';

export const toPublicFileUrl = webMethod(
  Permissions.SiteMember,
  async (fileUrl) => {
    if (typeof fileUrl !== 'string' || !fileUrl.startsWith('wix:')) {
      throw new Error('invalid file');
    }
    return mediaManager.getFileUrl(fileUrl);
  }
);
