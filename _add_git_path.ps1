$userPath = [Environment]::GetEnvironmentVariable('Path','User')
if ($userPath -notlike '*C:\Program Files\Git\cmd*') {
    $newPath = if ($userPath) { $userPath + ';C:\Program Files\Git\cmd' } else { 'C:\Program Files\Git\cmd' }
    [Environment]::SetEnvironmentVariable('Path', $newPath, 'User')
    Write-Output 'Git path added to user PATH'
} else {
    Write-Output 'Git path already present in user PATH'
}
