import PropTypes from 'prop-types';
import { Dropdown, Container, Row, Col, InputGroup, FormControl, Button } from 'react-bootstrap';
import { ModelCards } from '../components/CardComp';
import PaginationComponent from '../components/PaginationComponent';
import { useState } from 'react';

export const ModelPage = ({
  title,
  data,
  totalItems,
  itemsPerPage,
  currentPage,
  setPageNumber,
  setSort,
  filterOptions,
  sortOptions,
}) => {
  const [currentFilter, setCurrentFilter] = useState(''); // Add state for the current filter

  // Handle page change
  const handlePageChange = (pageNumber) => {
    setPageNumber(pageNumber);
  };

  const handleFilterChange = (selectedFilter) => {
    setCurrentFilter(selectedFilter);
    // You can implement the filter logic here
  };

  const handleSort = (selectedSort) => {
    setSort(selectedSort);
    // You can implement the sort logic here
  };

  return (
    <div className="ModelPage" style={{ minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      {/* Title */}
      <Container className="mt-4 text-center">
        <h2>{title}</h2>
      </Container>

      {/* Filter and Search Section */}
      <Container className="mt-4">
        <Row>
          {/* Filter Dropdown */}
          <Col md={4}>
            <Dropdown>
              <Dropdown.Toggle variant="success" id="dropdown-basic">
                Filter
              </Dropdown.Toggle>

              <Dropdown.Menu>
                {filterOptions.map((option, index) => (
                  <Dropdown.Item
                    key={index}
                    onClick={() => handleFilterChange(option)}
                  >
                    {option}
                  </Dropdown.Item>
                ))}
              </Dropdown.Menu>
            </Dropdown>
          </Col>

          {/* Sort Dropdown */}
          <Col md={4} className="text-center">
            <Dropdown>
              <Dropdown.Toggle variant="success" id="dropdown-basic">
                Sort By
              </Dropdown.Toggle>

              <Dropdown.Menu>
                {sortOptions.map((option, index) => (
                  <Dropdown.Item
                    key={index}
                    onClick={() => handleSort(option)}
                  >
                    {option}
                  </Dropdown.Item>
                ))}
              </Dropdown.Menu>
            </Dropdown>
          </Col>

          {/* Search Button */}
          <Col md={4} className="text-right">
            <InputGroup className="mb-3">
              <FormControl
                placeholder="Search"
                aria-label="Search"
                aria-describedby="search-button"
              />
              <Button variant="outline-primary" id="search-button">
                Search
              </Button>
            </InputGroup>
          </Col>
        </Row>
      </Container>

      {/* Card Grid */}
      <Container className="mt-4">
        <Row>
          {data.map((card, index) => (
            <Col md={3} key={index} style={{ marginBottom: '16px' }}>
              <ModelCards
                imgSrc={card.imgSrc}
                title={card.title}
                description={card.description}
                link={card.link}
                field1={card.field1}
                field2={card.field2}
                field3={card.field3}
                field4={card.field4}
                field5={card.field5}
              />
            </Col>
          ))}
        </Row>
      </Container>

      {/* Pagination Component */}
      <Container className="mt-4" style={{ flex: 1, display: 'flex', alignItems: 'flex-end', justifyContent: 'center' }}>
        <PaginationComponent
          totalItems={totalItems}
          itemsPerPage={itemsPerPage}
          currentPage={currentPage}
          onPageChange={handlePageChange}
        />
      </Container>
    </div>
  );
};

ModelPage.propTypes = {
  title: PropTypes.string.isRequired,
  data: PropTypes.arrayOf(PropTypes.shape({
    imgSrc: PropTypes.string.isRequired,
    title: PropTypes.string.isRequired,
    description: PropTypes.string.isRequired,
    link: PropTypes.string.isRequired,
    field1: PropTypes.string,
    field2: PropTypes.string,
    field3: PropTypes.string,
    field4: PropTypes.string,
    field5: PropTypes.string,
  })).isRequired,
  totalItems: PropTypes.number.isRequired,
  itemsPerPage: PropTypes.number.isRequired,
  currentPage: PropTypes.number.isRequired,
  setPageNumber: PropTypes.func.isRequired,
  setSort: PropTypes.func.isRequired,
  filterOptions: PropTypes.arrayOf(PropTypes.string).isRequired,
  sortOptions: PropTypes.arrayOf(PropTypes.string).isRequired,
};

export default ModelPage;
