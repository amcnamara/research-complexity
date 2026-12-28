import Digit

/-! A finite decision tree denotes the acyclic program sharing equal
rooted subtrees. The inventory counts the distinct subtrees, leaves included. -/
namespace Threshold

inductive Wire
  | addr (j : ℕ) (right : Bool)
  | cell (j : ℕ)

def Input.reply (y : Input) : Wire → Bool
  | .addr j b => y.bit j b
  | .cell j => y.table j

structure Log where
  addr : Trace
  cells : List ℕ
  out : Bool

def before (a : Trace) (c : List ℕ) (z : Log) : Log :=
  ⟨a ++ z.addr,c ++ z.cells,z.out⟩

inductive Tree
  | done (out : Bool)
  | ask (w : Wire) (next : Bool → Tree)

namespace Tree
open Wire

def run (y : Input) : Tree → Log
  | done b => ⟨[],[],b⟩
  | ask (.addr j b) f => before [(j,b)] [] ((f (y.bit j b)).run y)
  | ask (.cell j) f => before [] [j] ((f (y.table j)).run y)

def skip (w : Wire) (t : Tree) := ask w fun _ => t

def scan (cells : List ℕ) (t : Tree) := cells.foldr (fun j u => skip (.cell j) u) t
def down (l len : ℕ) (t : Tree) := scan (List.range' l len).reverse t
def finish (h l : ℕ) (b : Bool) := scan (List.range' l (h-l)) (done b)

def pass (s : ℕ) (p flip both : Bool) (d : ℕ) (exit : ℕ → Bool → Tree) : Tree :=
  match d with
  | 0 => exit 0 p
  | d+1 =>
    let c := side p flip
    ask (.addr s c) fun b =>
      let child := pass (s+1) (p ^^ b) flip both d
        fun j q => exit (gain b d + j) q
      if both then skip (.addr s (!c)) child else child

def start (s d : ℕ) (flip both : Bool) (exit : ℕ → Bool → Tree) :=
  pass s false flip both d exit

def discard (s : ℕ) (t : ℕ) (u : Tree) : Tree :=
  match t with
  | 0 => u
  | t+1 => skip (.addr s false) (skip (.addr s true) (discard (s+1) t u))

/-- All failures at a node enter one replay after the later positions are consumed. -/
def rescue (h s l d t : ℕ) : Tree :=
  let replay := start s d false true fun j _ => finish h (l + j*2^t) false
  discard (s+d) t replay

def decoder (h s l d t : ℕ) (children : ℕ → Tree) (p : Bool) :=
  start s d true false fun j q =>
    if p = q then children j else rescue h s l d t

def branch (h s l d t : ℕ) (children : ℕ → Tree) :=
  start s d false false fun j p =>
    down l (j*2^t) (decoder h s l d t children p)

def block (h s l : ℕ) : List ℕ → Tree
  | [] => ask (.cell l) fun b => finish h (l+1) b
  | d :: ds => branch h s l d ds.sum fun j =>
      block h (s+d) (l + j*2^ds.sum) ds

def program (ds : List ℕ) := block (2^ds.sum) 0 0 ds

lemma run_scan (y : Input) (cs : List ℕ) (t : Tree) :
    (scan cs t).run y = before [] cs (t.run y) := by
  induction cs with
  | nil => rfl
  | cons j js ih =>
    change (skip (.cell j) (scan js t)).run y = _
    rw [skip,run,ih]
    rfl

lemma run_finish (y : Input) (h l : ℕ) (b : Bool) :
    (finish h l b).run y = ⟨[],List.range' l (h-l),b⟩ := by
  simp [finish,run_scan,before,run]

lemma run_pass (y : Input) (s : ℕ) (p f r : Bool) (d : ℕ) (e : ℕ → Bool → Tree) :
    (pass s p f r d e).run y =
      before (y.probes s p f r d) [] ((e (y.digit s p f d) (y.parity s p f d)).run y) := by
  induction d generalizing s p e with
  | zero => rfl
  | succ d ih =>
    cases r <;> simp only [pass,run,Bool.false_eq_true,if_false,if_true,skip,ih,
      Input.probes,Input.digit,Input.parity,before,List.cons_append,List.nil_append]

lemma run_start (y : Input) (s d : ℕ) (f r : Bool) (e : ℕ → Bool → Tree) :
    (start s d f r e).run y =
      before (y.probes s false f r d) []
        ((e (y.digit s false f d) (y.parity s false f d)).run y) :=
  run_pass _ _ _ _ _ _ _

end Tree
end Threshold
