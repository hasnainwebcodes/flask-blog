-- phpMyAdmin SQL Dump
-- version 4.6.5.2
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1:3308
-- Generation Time: Sep 04, 2025 at 09:05 AM
-- Server version: 10.1.21-MariaDB
-- PHP Version: 7.1.1

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `blog`
--

-- --------------------------------------------------------

--
-- Table structure for table `contact`
--

CREATE TABLE `contact` (
  `no` int(11) NOT NULL,
  `name` varchar(20) NOT NULL,
  `email` varchar(20) NOT NULL,
  `phone` varchar(12) NOT NULL,
  `message` varchar(500) NOT NULL,
  `date` datetime NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `contact`
--

INSERT INTO `contact` (`no`, `name`, `email`, `phone`, `message`, `date`) VALUES
(1, 'Hasnain Raza', 'vighiorazahasnain@gm', '03413253785', 'hi hasnain bhai', '2025-08-21 15:35:15'),
(2, 'Hasnain Raza', 'vighiorazahasnain@gm', '03413253785', 'Hi this is our first mssage', '2025-08-24 10:13:11'),
(3, 'Hasnain Raza', 'vighiorazahasnain@gm', '03413253785', 'Hi this is our first message', '2025-08-24 10:24:40'),
(4, 'hasnain raza vighio', 'vighiorazahasnain@gm', '03000000000', 'hi this is our secong message', '2025-08-24 10:26:06'),
(5, 'Hasnain Raza', 'vighiorazahasnain@gm', '000000000000', 'This is the mesaga', '2025-08-25 10:17:27'),
(6, 'Aalia Raza', 'vighiohasnainraza@gm', '00000000000', 'And another message', '2025-08-25 10:18:20');

-- --------------------------------------------------------

--
-- Table structure for table `posts`
--

CREATE TABLE `posts` (
  `no` int(11) NOT NULL,
  `title` varchar(20) NOT NULL,
  `sub` varchar(50) NOT NULL,
  `content` text NOT NULL,
  `img` varchar(50) NOT NULL,
  `writer` varchar(20) NOT NULL,
  `slug` varchar(20) NOT NULL,
  `date` datetime NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `posts`
--

INSERT INTO `posts` (`no`, `title`, `sub`, `content`, `img`, `writer`, `slug`, `date`) VALUES
(7, 'Post', 'Post-for', 'This is a post for development purpose', 'post-sample-image.jpg', 'V. hasnain', 'first', '2025-09-01 10:02:51'),
(8, 'Development post', 'test', 'This is another post just for development purposes', 'post-bg.jpg', 'V. Hasnain', 'second', '2025-09-01 10:04:39'),
(9, 'A post', 'Only post', 'This is a devlopment purpose post', 'post-sample-image.jpg', 'V. Hasnain', 'post', '2025-09-01 10:15:35'),
(10, 'Just post', 'test', 'This is another post for Development purpose so sit back and chill', 'post-bg.jpg', 'V. Hasnain', 'third', '2025-09-01 12:12:42'),
(11, 'The fifth', 'Fifth post', 'This is the fifth post for Development purpose and test', 'post-bg.jpg', 'V. Waqas', 'fifth', '2025-09-01 12:14:12'),
(12, 'Sixth', 'Sixth post ', 'Development purpose post no sixth ', 'post-bg.jpg', 'S. Zakir', 'sixth', '2025-09-01 12:15:12'),
(13, 'Seven post', 'This is another post', 'This is the seventh post of my blog ', 'post-sample-image.jpg', 'seven', 'seventh', '2025-09-01 12:17:11'),
(14, 'Eightth', 'This is another post', 'This is the eight post in my blog', 'post-sample-image.jpg', 'S. Shahbaz', 'eiht', '2025-09-01 12:17:59'),
(15, 'Second last', 'This is ninth post', 'This is ninth post for my blog and second last too.', 'post-sample-image.jpg', 'L. Mohsin', 'ninth', '2025-09-01 12:19:07'),
(16, 'Last one', 'Last post', 'this is last post of my blog what are you thinking about my blog please subscribe the feedback in contact', 'post-sample-image.jpg', 'A. Iqrar', 'last-ten', '2025-09-01 12:20:49'),
(17, 'Testing', 'testing', 'Testing', 'post-bg.jpg', 'testing', 'testing', '2025-09-02 09:49:18');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `contact`
--
ALTER TABLE `contact`
  ADD PRIMARY KEY (`no`);

--
-- Indexes for table `posts`
--
ALTER TABLE `posts`
  ADD PRIMARY KEY (`no`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `contact`
--
ALTER TABLE `contact`
  MODIFY `no` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;
--
-- AUTO_INCREMENT for table `posts`
--
ALTER TABLE `posts`
  MODIFY `no` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=18;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
