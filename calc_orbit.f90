	program calc_orbit

	integer::i, n
	integer::L,m
	integer :: istep, nstep
	real :: dt, t
	real,dimension(4)::r,omega,theta,x,y,vx,vy
	character(len=20) :: fname
	
	! set param
	L=10
	m=1
	r = (/1,2,3,4/)
	! all number of array 
	n = size(r) 
	omega = L / (m * r**2)
	theta = 0.0	
	nstep = 200
	dt = 0.05
	
	!open file
	do i = 1,n
	  write(fname, '(A,I0,A)') 'orbit_', i, '.txt'
	  open(unit=10+i, file=fname)
	enddo

	! calc position
	
	do istep = 0, nstep
	  t = istep * dt
	  do i = 1,n
	    theta(i) = theta(i) + omega(i) * dt
	    x(i) = r(i) * cos(theta(i))
	    y(i) = r(i) * sin(theta(i))

	    vx(i) = - r(i) * omega(i) * sin(theta(i))
	    vy(i) =   r(i) * omega(i) * cos(theta(i))

	    write(10+i ,'(f8.3,1x, 5f12.6)')t,x(i),y(i),vx(i),vy(i)

	  enddo
	enddo

	!output
	do i = 1,n
	  close(10+1)
	enddo

	end program calc_orbit
	


	   


	
	
	
