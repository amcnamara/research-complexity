import Mathlib.Data.Bool.Basic
import Mathlib.Tactic.ByContra

/-! Two answers per step. For a successful split exactly one answer is
forced by the specified profiles. The other answer is unrestricted. -/
namespace PairProbe

def paint (phase b : Bool) : Bool := if b then !phase else phase

def Law (phase y z l r : Bool) : Prop :=
  (if y = z then l else r) = paint phase y

theorem step (phase y z l r : Bool) (h : Law phase y z l r) :
    (l = r → l = paint phase y) ∧ (l ≠ r → l = paint phase z) := by
  cases phase <;> cases y <;> cases z <;> cases l <;> cases r <;>
    simp_all [Law, paint]

abbrev Stream := ℕ → Bool
abbrev Ask := ℕ → ℕ → Bool × Bool

def Fits (phase : Bool) (x : Stream) (p : List Bool) :=
  ∀ i (h : i < p.length), p[i] = paint phase (x i)

theorem extend {phase b : Bool} {x : Stream} {p : List Bool}
    (f : Fits phase x p) (a : b = paint phase (x p.length)) :
    Fits phase x (p ++ [b]) := by
  intro i hi
  by_cases h : i < p.length
  · rw [List.getElem_append_left h]
    exact f i h
  · have eq : i = p.length := by simp at hi; omega
    subst i
    simpa using a

-- The loop sees just the reply function and the current prefix lengths.
def scan (m : ℕ) (ask : Ask) : ℕ → List Bool → List Bool → List Bool × List Bool
  | 0, p, q => (p, q)
  | gas+1, p, q =>
      if p.length < m ∧ q.length < m then
        let (l,r) := ask p.length q.length
        if l = r then scan m ask gas (p ++ [l]) q
        else scan m ask gas p (q ++ [l])
      else (p, q)

def Good (m : ℕ) (phase : Bool) (y z : Stream) (ask : Ask) :=
  ∀ i, i < m → ∀ j, j < m →
    Law phase (y i) (z j) (ask i j).1 (ask i j).2

def Complete (m : ℕ) (phase : Bool) (y z : Stream) (t : List Bool × List Bool) :=
  Fits phase y t.1 ∧ Fits phase z t.2 ∧ (t.1.length = m ∨ t.2.length = m)

theorem loop {m : ℕ} {phase : Bool} {y z : Stream} {ask : Ask}
    (ok : Good m phase y z ask) (gas : ℕ) (p q : List Bool)
    (hp : Fits phase y p) (hq : Fits phase z q)
    (a : p.length ≤ m) (b : q.length ≤ m)
    (time : 2*m ≤ p.length + q.length + gas + 1) :
    Complete m phase y z (scan m ask gas p q) := by
  induction gas generalizing p q with
  | zero =>
    exact ⟨hp, hq, by change p.length = m ∨ q.length = m; omega⟩
  | succ gas ih =>
    rw [scan]
    split
    · rename_i more
      have st := step _ _ _ _ _ (ok _ more.1 _ more.2)
      dsimp only
      split
      · rename_i eq
        exact ih _ _ (extend hp (st.1 eq)) hq (by simp; omega) b (by simp; omega)
      · rename_i ne
        exact ih _ _ hp (extend hq (st.2 ne)) a (by simp; omega) (by simp; omega)
    · exact ⟨hp, hq, by change p.length = m ∨ q.length = m; omega⟩

theorem recover {m : ℕ} {phase : Bool} {y z : Stream} {ask : Ask}
    (ok : Good m phase y z ask) :
    Complete m phase y z (scan m ask (2*m-1) [] []) := by
  exact loop ok _ _ _ (by simp [Fits]) (by simp [Fits]) (by simp) (by simp) (by simp; omega)

theorem unpaint (phase x : Bool) : paint phase (paint phase x) = x := by
  cases phase <;> cases x <;> decide

#print axioms step
#print axioms extend
#print axioms loop
#print axioms recover
#print axioms unpaint
end PairProbe
