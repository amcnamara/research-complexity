import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Finset.Card
import Mathlib.Data.List.Nodup

namespace Survivor
variable {I : Type}

def parity (x : I → Bool) : List I → Bool
  | [] => false
  | i::r => x i ^^ parity x r

theorem parityXor (x y : I → Bool) (r : List I) :
    parity (fun i => x i ^^ y i) r = (parity x r ^^ parity y r) := by
  induction r with
  | nil => rfl
  | cons j r ih =>
    simp only [parity,ih]
    cases x j <;> cases y j <;> cases parity x r <;> cases parity y r <;> rfl

theorem noFalse (x : I → Bool) (s : I → Bool) (r : List I)
    (zero : ∀ i ∈ r, x i = false) : parity (fun i => s i && x i) r = false := by
  induction r with
  | nil => rfl
  | cons j r ih =>
    simp [parity,zero j (by simp),ih (fun i hi => zero i (by simp [hi]))]

variable [DecidableEq I]

def toggle (i : I) (s : I → Bool) := fun j => if j = i then !(s j) else s j

theorem toggleTwice (i : I) (s : I → Bool) : toggle i (toggle i s) = s := by
  funext j
  by_cases he : j = i <;> simp [toggle,he]

def detect (x : I → Bool) (r : List I) (s : I → Bool) :=
  parity (fun i => s i && x i) r

theorem opposite (x : I → Bool) (r : List I) (s : I → Bool)
    (i : I) (diff : x i = true) (once : r.Nodup) :
    detect x r (toggle i s) = if i ∈ r then !(detect x r s) else detect x r s := by
  induction r with
  | nil => simp [detect,parity]
  | cons j r ih =>
    have hx := ih (List.nodup_cons.mp once).2
    have notin := (List.nodup_cons.mp once).1
    unfold detect at *
    simp only [parity,List.mem_cons,hx]
    by_cases same : j = i
    · subst j
      simp [toggle,notin,diff]
    have eq : toggle i s j = s j := by simp [toggle,same]
    rw [eq]
    simp only [Ne.symm same, false_or]
    split
    · cases s j <;> cases x j <;> simp
    · rfl

/-- At a nonzero discrepancy exactly as many masks detect as miss. -/
theorem halves [Fintype I] (x : I → Bool) (r : List I) (i : I)
    (diff : x i = true) (once : r.Nodup) (mem : i ∈ r) :
    Fintype.card {s // detect x r s = true} =
    Fintype.card {s // detect x r s = false} := by
  have change : ∀ s, detect x r (toggle i s) = !(detect x r s) := by
    intro s
    rw [opposite x r s i diff once, if_pos mem]
  apply Fintype.card_congr
  exact {
    toFun := fun s => ⟨toggle i s.val, by rw [change,s.property]; rfl⟩
    invFun := fun s => ⟨toggle i s.val, by rw [change,s.property]; rfl⟩
    left_inv := fun s => Subtype.ext (toggleTwice i s.val)
    right_inv := fun s => Subtype.ext (toggleTwice i s.val) }

omit [DecidableEq I] in
/-- If some sampled equation is among the first K, there cannot be K
    equations strictly earlier than the sample cutoff. -/
theorem rankBound (s : Finset I) (time : I → Nat) (K cutoff : Nat)
    (rank : I → Nat) (inj : Function.Injective rank)
    (sorted : ∀ i ∈ s, ∀ j ∈ s, time i < time j → rank i < rank j)
    (sample : ∃ j ∈ s, rank j < K ∧ cutoff ≤ time j) :
    (s.filter fun i => time i < cutoff).card < K := by
  obtain ⟨j,hj,small,hit⟩ := sample
  have incl : (s.filter fun i => time i < cutoff).image rank ⊆ Finset.range (rank j) := by
    intro k hk
    obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp hk
    obtain ⟨mem,lt⟩ := Finset.mem_filter.mp hi
    exact Finset.mem_range.mpr (sorted i mem j hj (lt_of_lt_of_le lt hit))
  have e := Finset.card_le_card incl
  rw [Finset.card_image_of_injective _ inj, Finset.card_range] at e
  exact lt_of_le_of_lt e small

#print axioms parityXor
#print axioms noFalse
#print axioms halves
#print axioms rankBound
end Survivor
