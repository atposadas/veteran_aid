import React from 'react';
import {Card, Row, Col} from 'react-bootstrap';
import { ToolCard } from "../components/CardComp"
import 'bootstrap/dist/css/bootstrap.min.css';
import '../styles/CardComp.css'

export const ToolGrid = () => (
    <div className="p-2 tool-grid">
        <Row className='justify-content-center'>
            <Col md={3}><ToolCard toolName="React.js" toolImage= "https://react.dev/images/og-home.png" toolUrl="https://reactjs.org/" toolDescription="Front-end JavaScript library"/></Col>
            <Col md={3}><ToolCard toolName="React Bootstrap" toolImage= "https://avatars.githubusercontent.com/u/6853419?s=200&v=4" toolUrl="https://react-bootstrap.netlify.app/" toolDescription="CSS bootstrap framework for React"/></Col>
            <Col md={3}><ToolCard toolName="VSCode" toolImage="https://cdn.thenewstack.io/media/2021/10/4f0ac3e0-visual_studio_code.png" toolUrl="https://code.visualstudio.com/" toolDescription="Source-code editor made by Microsoft"/></Col>
            <Col md={3}><ToolCard toolName="GitLab" toolImage= "https://about.gitlab.com/nuxt-images/open-graph/open-graph-gitlab.png" toolUrl="https://about.gitlab.com/" toolDescription="DevSecOps Platform/Web-based Git repository"/></Col>
            <Col md={3}><ToolCard toolName="GitLab API" toolImage="https://about.gitlab.com/nuxt-images/open-graph/open-graph-gitlab.png" toolUrl="https://docs.gitlab.com/ee/api/" toolDescription="API that interacts with GitLab"/></Col>
            <Col md={3}><ToolCard toolName="NameCheap" toolImage= "https://pbs.twimg.com/profile_images/1250692584240005120/y54liLfl_400x400.jpg" toolUrl="https://www.namecheap.com/" toolDescription="Domain Name Registrar"/></Col>
            <Col md={3}><ToolCard toolName="Zoom" toolImage= "https://www.shsu.edu/dept/it@sam/tech-tutorials/zoom/images/zoom.png" toolUrl="https://zoom.us/" toolDescription="Cloud-based commuications platform"/></Col>
            <Col md={3}><ToolCard toolName="PostMan" toolImage= "https://cdn.cookielaw.org/logos/70564414-548a-4286-8ad7-04d95b172a08/e26443c0-68d1-47c8-b8fc-9bc765da2e95/3a159462-db70-43cf-a27d-f602a6baed44/pm-logo-horiz.png" toolUrl="https://www.postman.com/" toolDescription="API platform for building and using APIs"/></Col>
            <Col md={3}><ToolCard toolName="AWS" toolImage= "https://play-lh.googleusercontent.com/u_f6r0YV93zRmSO4-SBUlyzpnyNAI0gNATKat6URmcPvtmuCl2P7K9kr6al2A2InHrE" toolUrl="https://aws.amazon.com/?nc2=h_lg" toolDescription="Popular cloud computing platform"/></Col>
            <Col md={3}><ToolCard toolName="Docker" toolImage=  "https://appmaster.io/api/_files/QsSz55Kp9QZnZyprJbMRcX/download/" toolUrl=" https://www.docker.com/" toolDescription="Open platform for developing, shipping, and running applications"/></Col>
        </Row>
    </div>
);  

export default ToolGrid;
