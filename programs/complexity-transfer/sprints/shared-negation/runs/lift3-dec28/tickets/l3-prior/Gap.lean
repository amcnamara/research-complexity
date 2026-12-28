import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod

/-! Finite counting step for two monotone completions. -/
namespace Gap

def wrap (above leaves base payload : Bool) : Bool :=
  (above && payload) || (leaves && base)

theorem promised (a j f p : Bool) (yes : f = true → j = true)
    (no : f = false → a = false) : wrap a j f p = f := by
  cases f
  · simp [wrap, no rfl]
  · simp [wrap, yes rfl]

theorem inside (f p : Bool) : wrap true false f p = p := by simp [wrap]

variable {I X W : Type}

/-- The parameter is the neutral element of the binary operation. -/
def combine (b x y : Bool) := if b then x && y else x || y

def answer (L R : I → W → Bool) (b : Bool) (ij : I × I) (w : W) :=
  combine b (L ij.1 w) (R ij.2 w)

/-- Two independently readable families on a common face, with constant probes
for turning either side off (OR) or on (AND). -/
theorem recover (f : I → X → Bool) (dist : Function.Injective f)
    (point : Bool → X) (probe : ∀ i b, f i (point b) = b)
    (face : X → X → W) (L R : I → W → Bool)
    (left : ∀ i x y, L i (face x y) = f i x)
    (right : ∀ i x y, R i (face x y) = f i y)
    (b : Bool) : Function.Injective (answer L R b) := by
  intro i j eq
  apply Prod.ext
  · apply dist
    funext x
    have hx := congrFun eq (face x (point b))
    cases b <;> simpa [answer, combine, left, right, probe] using hx
  · apply dist
    funext y
    have hy := congrFun eq (face (point b) y)
    cases b <;> simpa [answer, combine, left, right, probe] using hy

/-- A single pair simultaneously avoids both short descriptions. The code
can overcount physical circuits or assign arbitrary meanings to invalid codes. -/
theorem hardPair {C : Type} [Fintype I] [Fintype C] (decode : C → W → Bool)
    (L R : I → W → Bool) (inj : ∀ b, Function.Injective (answer L R b))
    (room : 2 * Fintype.card C < Fintype.card I * Fintype.card I) :
    ∃ ij, ∀ b c, answer L R b ij ≠ decode c := by
  classical
  by_contra h
  have enc : ∀ ij, ∃ bc : Bool × C, answer L R bc.1 ij = decode bc.2 := by
    intro ij
    by_contra hh
    exact h ⟨ij, fun b c eq => hh ⟨(b,c), eq⟩⟩
  let code := fun ij => Classical.choose (enc ij)
  have spec (ij) : answer L R (code ij).1 ij = decode (code ij).2 :=
    Classical.choose_spec (enc ij)
  have hc : Function.Injective code := by
    intro i j eq
    have hi := spec i
    rw [eq] at hi
    exact inj _ (hi.trans (spec j).symm)
  have hc' := Fintype.card_le_of_injective code hc
  rw [Fintype.card_prod, Fintype.card_prod, Fintype.card_bool] at hc'
  exact (Nat.not_le.mpr room) hc'

#print axioms promised
#print axioms inside
#print axioms recover
#print axioms hardPair
end Gap
