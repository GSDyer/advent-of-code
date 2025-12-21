## Create new day file:
#  .\new_day.ps1 -day ## -year ####

param(
    [int]$day,
    [int]$year = 2015
)

# Format day number with leading zero
$dayStr = "{0:D2}" -f $day

# Paths
$yearFolder = "$year"
$templateFile = "template.py"
$newDayFile = "$yearFolder/day$dayStr.py"
$inputFile = "$yearFolder/inputs/day$dayStr.txt"

# Create year folder if it doesn't exist
if (!(Test-Path $yearFolder)) {
    New-Item $yearFolder -ItemType Directory
}

# Create inputs folder if it doesn't exist
$inputsFolder = "$yearFolder/inputs"
if (!(Test-Path $inputsFolder)) {
    New-Item $inputsFolder -ItemType Directory
}

# Copy template to new day file
if (Test-Path $newDayFile) {
    Write-Host "Day file already exists: $newDayFile"
}
else {
    Copy-Item $templateFile $newDayFile
}

# Create empty input file if it doesn't exist
if (!(Test-Path $inputFile)) {
    New-Item $inputFile -ItemType File
}

Write-Host "$year Day $dayStr setup complete!"
Write-Host "Edit '$newDayFile' and '$inputFile' to start coding."