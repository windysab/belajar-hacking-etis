# ☁️ Cloud Security

## Apa itu?
Keamanan infrastruktur cloud (AWS, Azure, GCP) — salah konfigurasi = data bocor!

## Analogi
Cloud itu **penyimpanan barang di gudang sewaan**. Kalau kamu ganti kunci gudangnya jadi gampang dibuka → siapa saja bisa ambil barang!

## Serangan Umum

| Target | Serangan | Contoh |
|--------|----------|--------|
| **S3 Bucket** | Public access | `aws s3 ls s3://target --no-sign-request` |
| **IAM** | Privilege escalation | `iam:GetUser`, `sts:AssumeRole` |
| **EC2 SSRF** | Metadata service | `http://169.254.169.254/latest/meta-data/` |
| **Lambda** | Code injection | Environment variable leak |

## Pertahanan
- ✅ **Least privilege IAM**
- ✅ **Encryption at rest & transit**
- ✅ **MFA everywhere**
- ✅ **CloudTrail logging**
- ✅ **Security groups & NACLs**
