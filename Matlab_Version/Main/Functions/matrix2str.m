function str = matrix2str(M)
    [m, n] = size(M);
    str = '';
    fmt = ' % .5e';  % 5 digits in scientific notation, space before number

    for i = 1:m
        for j = 1:n
            str = [str, sprintf(fmt, M(i,j))];
        end
        str = [str, newline];
    end
end
