import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card

/-! Simulate a padded reverse conversation by one supplier table.
The observer procedure takes the already supplied table and its own
input. It can start from a totally incorrect draft of reverse bits. -/

namespace PowerCheck

abbrev Bits (n : ℕ) := Fin n → Bool
abbrev Table (R F : ℕ) := Bits R → Bits F

variable {R F : ℕ} {Y : Type}

/-- Each reverse bit depends only on earlier reverse choices, for this
fixed observer input and supplier table. All forward bits are in the row. -/
def Causal (f : Bits R → Bits R) :=
  ∀ (v w : Bits R) (i : Fin R), (∀ j : Fin R, j.val < i.val → v j = w j) → f v i = f w i

def update (reply : Y → Bits R → Bits F → Bits R) (y : Y) (A : Table R F) (d : Bits R) :=
  reply y d (A d)

def iterateDraft (f : Bits R → Bits R) (initial : Bits R) : ℕ → Bits R
  | 0 => initial
  | k+1 => f (iterateDraft f initial k)

lemma agree {f : Bits R → Bits R} (h : Causal f) (k : ℕ) (u v : Bits R) :
    ∀ i : Fin R, i.val < k → iterateDraft f u k i = iterateDraft f v k i := by
  induction k with
  | zero => intro i hi; omega
  | succ k ih =>
    intro i hi
    exact h _ _ i (fun j hj => ih j (by omega))

lemma shift (f : Bits R → Bits R) (u : Bits R) (k : ℕ) :
    iterateDraft f (f u) k = f (iterateDraft f u k) := by
  induction k with
  | zero => rfl
  | succ k ih => exact congrArg f ih

def recover (reply : Y → Bits R → Bits F → Bits R) (y : Y) (A : Table R F) : Bits R :=
  iterateDraft (update reply y A) (fun _ => false) R

theorem recovered (reply : Y → Bits R → Bits F → Bits R) (y : Y) (A : Table R F)
    (h : Causal (update reply y A)) :
    let v := recover reply y A
    reply y v (A v) = v ∧ ∀ w, reply y w (A w) = w → w = v := by
  let f := update reply y A
  let init : Bits R := fun _ => false
  change f (iterateDraft f init R) = iterateDraft f init R ∧
    ∀ w, f w = w → w = iterateDraft f init R
  constructor
  · rw [← shift f init R]
    exact funext fun i => agree h R (f init) init i i.isLt
  intro w hw
  have constant (k : ℕ) : iterateDraft f w k = w := by
    induction k with
    | zero => rfl
    | succ k ih => rw [iterateDraft,ih,hw]
  exact (constant R).symm.trans (funext fun i => agree h R w init i i.isLt)

/-- All possible rows are charged, including hypothetical aborts,
flags and terminal reply data. There is no address channel. -/
theorem bitCount (R F : ℕ) : Fintype.card (Table R F) = 2^(F*2^R) := by
  simp [Table,Bits,Fintype.card_fun,pow_mul]

#print axioms recovered
#print axioms bitCount
end PowerCheck
