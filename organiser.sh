#!/bin/sh
archiveDir="archive"
if [ ! -d "$archiveDir" ]; then
    mkdir "$archiveDir"
fi
csvFiles=$(find . -maxdepth 1 -type f -name "*.csv")
logFile="organizer.log"  

for csvFile in $csvFiles; do
    BASENAME=$(basename "$csvFile")
    TIMESTAMP=$(date +%Y%m%d-%H%M%S)
    NAME_ONLY="${BASENAME%.*}"   
    EXTENSION="${BASENAME##*.}" 
    NEW_NAME="${NAME_ONLY}-${TIMESTAMP}.${EXTENSION}" 


{
        echo "---------------------------------------------------------"
        echo "Archived: $BASENAME → $archiveDir/$NEW_NAME"
        echo "Timestamp: $TIMESTAMP"
        echo "Content:"
        cat "$csvFile"
        echo ""
    } >> "$logFile"

    mv "$csvFile" "$archiveDir/$NEW_NAME"
done