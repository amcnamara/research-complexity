import Mathlib.Data.Bool.Basic

/- A retained tree has one site above each binary fork and reference.
   Each site can carry an entire private chain, possibly empty. The
   public tree has reference ports. Plug each into its earlier root. -/
namespace SharingCheck
variable {X V : Type}

structure Chain (X : Type) where
  run : X → Bool → Bool
  mono : ∀ x, run x false ≤ run x true

inductive Op where
  | conj
  | disj

def calcGate (op : Op) (x y : Bool) : Bool :=
  match op with
  | .conj => x && y
  | .disj => x || y

inductive Retained (X V : Type) where
  | ref (f : Chain X) (v : V)
  | fork (f : Chain X) (op : Op) (l r : Retained X V)

inductive Public (X V : Type) where
  | input (f : X → Bool)
  | port (v : V)
  | gate (op : Op) (l r : Public X V)

def Retained.eval (x : X) (v : V → Bool) : Retained X V → Bool
  | .ref f i => f.run x (v i)
  | .fork f op l r => f.run x (calcGate op (l.eval x v) (r.eval x v))

def Public.eval (x : X) (v : V → Bool) : Public X V → Bool
  | .input f => f x
  | .port i => v i
  | .gate op l r => calcGate op (l.eval x v) (r.eval x v)

def replaceChain (f : Chain X) (s : Public X V) : Public X V :=
  .gate .disj (.input (fun x => f.run x false))
    (.gate .conj s (.input (fun x => f.run x true)))

def compile : Retained X V → Public X V
  | .ref f i => replaceChain f (.port i)
  | .fork f op l r => replaceChain f (.gate op (compile l) (compile r))

theorem chain_value (f : Chain X) (x : X) (z : Bool) :
    (f.run x false || (z && f.run x true)) = f.run x z := by
  have h := f.mono x
  cases z <;> cases e : f.run x false <;> cases t : f.run x true <;> try rfl
  rw [e,t] at h
  exact False.elim ((by decide : ¬ (true ≤ false)) h)

theorem value (t : Retained X V) (x : X) (v : V → Bool) :
    (compile t).eval x v = t.eval x v := by
  induction t with
  | ref f i => exact chain_value f x (v i)
  | fork f op l r ih il =>
    simp only [compile,replaceChain,Public.eval,Retained.eval,ih,il]
    exact chain_value f x _

def refs : Retained X V → ℕ
  | .ref _ _ => 1
  | .fork _ _ l r => refs l + refs r

/-- A port connects to an earlier public vertex. A private input and
    each new binary gate cost one vertex each. -/
def cost : Public X V → ℕ
  | .port _ => 0
  | .input _ => 1
  | .gate _ l r => cost l + cost r + 1

theorem vertices (t : Retained X V) : cost (compile t) + 5 = 9 * refs t := by
  induction t with
  | ref f i => rfl
  | fork f op l r ih il =>
    simp only [refs,compile,replaceChain,cost]
    omega

/-- j is the total number of references to shared gates. Each such
    use contributes to a binary input port, including parallel wires. -/
theorem combine (e shared j emptyRoots nodes : ℕ)
    (mult : 2*shared ≤ j) (excess : e+shared = j)
    (roots : emptyRoots ≤ shared+1) (count : nodes ≤ emptyRoots+9*j) :
    nodes ≤ 19*e+1 := by omega

#print axioms SharingCheck.value
#print axioms SharingCheck.vertices
#print axioms SharingCheck.combine
end SharingCheck
