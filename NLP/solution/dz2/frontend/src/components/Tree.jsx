import { Link } from "react-router-dom";

function TreeBranch({ nodes, activePath }) {
  if (!nodes?.length) return null;
  return (
    <ul className="tree">
      {nodes.map((node) => {
        if (node.path) {
          return (
            <li key={node.path}>
              <Link className={activePath === node.path ? "active" : ""} to={`/p/${node.path}`}>
                {node.name}
              </Link>
            </li>
          );
        }
        return (
          <li key={`dir-${node.name}`}>
            <details open>
              <summary>
                <span className="chev">▸</span>
                {node.name}
              </summary>
              <TreeBranch nodes={node.children} activePath={activePath} />
            </details>
          </li>
        );
      })}
    </ul>
  );
}

export function Tree({ nodes, activePath }) {
  return <TreeBranch nodes={nodes} activePath={activePath} />;
}
