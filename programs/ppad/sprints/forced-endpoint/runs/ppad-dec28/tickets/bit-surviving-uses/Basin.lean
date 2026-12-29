import Cube

namespace Survivor
open Finset Function
variable {I C : Type}

/-- The unrestricted map is only required to act by the labelled row
    on a face. Fixed slots outside the face are never flipped. -/
def onFace (W : Set I) (u x : Word I) := ∀ j, j ∉ W → x j = u j

def compatible (F : Map I) (W : Set I) (u : Word I)
    (input output : I → Option C) :=
  ∀ i,
    (output i = none ∧ ∀ x y, onFace W u x → onFace W u y →
        (∀ j, input j = none → x j = y j) → F x i = F y i) ∨
    (∃ j b, input j = output i ∧ ∀ x, onFace W u x → F x i = (x j ^^ b))

variable [DecidableEq C]

theorem fixedFlip (tag : I → Option C) (x : Word I) (s : Finset C)
    (j : I) (out : tag j = none) : flip x tag s j = x j := by
  simp [flip,out]

theorem preserves {F : Map I} {W : Set I} {u x : Word I}
    {input output : I → Option C} (ok : compatible F W u input output)
    (off : ∀ j, j ∉ W → input j = none)
    (hx : onFace W u x) (s : Finset C) :
    F (flip x input s) = flip (F x) output s := by
  have fx : onFace W u (flip x input s) :=
    fun j hj => (fixedFlip input x s j (off j hj)).trans (hx j hj)
  funext i
  rcases ok i with ⟨n,keep⟩|⟨j,b,same,eq⟩
  · rw [fixedFlip _ _ _ _ n]
    exact keep _ _ fx hx (fixedFlip input x s)
  rw [eq _ fx]
  simp only [flip, eq _ hx, same]
  cases b <;> cases h : x j <;> split <;> rfl

theorem basinLimit [DecidableEq I] [Fintype C]
    {S P : Map I} (bs : binary S) (bp : binary P)
    (sole : noOtherSource S P) (d : Nat) (x y : Word I)
    (edge : S x = y) (back : P y = x)
    (bad : S (P^[d+1] x) ≠ P^[d] x)
    (W : Set I) (u : Word I) (fx : onFace W u x) (fy : onFace W u y)
    (a b : I → Option C) (rep : ∀ c, ∃ i, a i = some c)
    (offA : ∀ j, j ∉ W → a j = none) (offB : ∀ j, j ∉ W → b j = none)
    (f : compatible S W u a b) (g : compatible P W u b a) :
    2^(Fintype.card C - (2^(d+2)+2^d)) ≤ d+1 := by
  apply cube bs bp sole d x bad a rep
  intro s
  unfold tail
  rw [preserves f offA fx,edge,preserves g offB fy,back]

def frozen (F : Map I) (W : Set I) (u : Word I) (i : I) :=
  ∀ x y, onFace W u x → onFace W u y → F x i = F y i

def trim (S P : Map I) (v : Nat → Word I) : Nat → Set I
  | 0 => Set.univ
  | e+1 =>
    let W := trim S P v e
    {i | i ∈ W ∧ ¬frozen S W (v e) i ∧ ¬frozen P W (v e) i}

theorem interior {S P : Map I} (v : Nat → Word I) (L : Nat)
    (fwd : ∀ t < L, S (v t) = v (t+1))
    (rev : ∀ t < L, P (v (t+1)) = v t)
    (e t : Nat) (lo : e ≤ t) (hi : t+e ≤ L) :
    onFace (trim S P v e) (v e) (v t) := by
  induction e generalizing t with
  | zero => intro i h; exact (h trivial).elim
  | succ e ih =>
    intro i h
    by_contra ne
    apply h
    refine ⟨?_,?_,?_⟩
    · by_contra out
      exact ne ((ih t (by omega) (by omega) i out).trans
        (ih (e+1) (by omega) (by omega) i out).symm)
    · intro no
      have eq := no _ _ (ih (t-1) (by omega) (by omega)) (ih e (le_refl _) (by omega))
      rw [fwd (t-1) (by omega), Nat.sub_add_cancel (by omega : 1 ≤ t),
          fwd e (by omega)] at eq
      exact ne eq
    · intro no
      have eq := no _ _ (ih (t+1) (by omega) (by omega)) (ih (e+1+1) (by omega) (by omega))
      rw [rev t (by omega),rev (e+1) (by omega)] at eq
      exact ne eq

#print axioms basinLimit
#print axioms interior
end Survivor
