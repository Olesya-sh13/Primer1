#!/bin/bash

cat > testfile.sh << 'EOF'
#!/bin/bash
ls -la
EOF

chmod +x testfile.sh
ls -la