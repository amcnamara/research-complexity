import ReadOnce
import Mathlib.Data.Fintype.Pi

/-! Cross two prefixes with identical suffix values, even if their
sets of earlier table queries differ. The load estimate needs exact
answers off the diagonal. -/

namespace PartialRead
open FullRead Finset
variable {n : ℕ}

def mix (P : Finset (Wire n)) (z y : Input n) : Input n :=
  fun a => if a ∈ P then z a else y a

def probe (i : Addr n) (b : Bool) : Input n :=
  diag i (fun j => if j = i then b else false)

lemma live_output (P : Finset (Wire n)) (V : Table n) (i : Addr n)
    (fresh : Sum.inr i ∉ P) (b : Bool) :
    task (mix P (diag i V) (probe i b)) = b := by
  have rows (d : Bool) : row (mix P (diag i V) (probe i b)) d = i := by
    funext k
    simp [FullRead.row, mix, FullRead.diag, probe]
  unfold task
  rw [rows, rows, if_pos rfl]
  simp [mix, fresh, probe, FullRead.diag]

theorem common_bits (P Q : Finset (Wire n)) (V : Table n) (i j : Addr n)
    (fresh : Sum.inr i ∉ P)
    (same : ∀ y, task (mix P (diag i V) y) = task (mix Q (diag j V) y))
    (d : Bool) (k : Fin n) (known : Sum.inl (d,k) ∈ Q) : i k = j k := by
  let z := fun b => mix Q (diag j V) (probe i b)
  have f (b) : task (z b) = b := (same (probe i b)).symm.trans (live_output P V i fresh b)
  have rows (b c : Bool) : row (z b) c = row (z true) c := by
    funext a
    simp [FullRead.row, z, mix, probe, FullRead.diag]
  have eq : row (z true) false = row (z true) true := by
    by_contra no
    have := f true
    rw [task, if_neg no] at this
    contradiction
  have id : row (z true) true = i := by
    by_contra no
    have t := f true
    have s := f false
    rw [task, if_pos eq] at t
    rw [task, rows false false, rows false true, if_pos eq] at s
    have h : z true (.inr (row (z true) true)) = z false (.inr (row (z true) true)) := by
      simp only [z, mix, probe, FullRead.diag, Sum.elim_inr]
      split
      · rfl
      exact (if_neg no).trans (if_neg no).symm
    rw [s, t] at h
    contradiction
  have r : row (z true) d = i := by cases d; exact eq.trans id; exact id
  have bit := congrFun r k
  exact bit.symm.trans (by simp [FullRead.row, z, mix, known, FullRead.diag])

theorem capacity (D : Finset (Addr n)) (U : Finset (Fin n)) (V : Table n)
    (P : Addr n → Finset (Wire n)) (fresh : ∀ i ∈ D, Sum.inr i ∉ P i)
    (same : ∀ i ∈ D, ∀ j ∈ D, ∀ y, task (mix (P i) (diag i V) y) =
      task (mix (P j) (diag j V) y))
    (touched : ∀ j ∈ D, ∀ k ∈ U, ∃ d, Sum.inl (d,k) ∈ P j) :
    D.card ≤ 2^(n-U.card) := by
  let restrict := fun i : Addr n => fun k : ↥(Uᶜ : Finset (Fin n)) => i k
  have bound : D.card ≤ (univ : Finset (↥(Uᶜ : Finset (Fin n)) → Bool)).card := by
    apply card_le_card_of_injOn restrict (fun _ _ => mem_univ _)
    intro i hi j hj eq
    funext k
    by_cases h : k ∈ U
    · obtain ⟨d, hd⟩ := touched _ hj k h
      exact common_bits _ _ _ _ _ (fresh i hi) (same i hi j hj) d k hd
    exact congrFun eq ⟨k, mem_compl.mpr h⟩
  simpa [Fintype.card_fun, Finset.card_compl] using bound

#print axioms common_bits
#print axioms capacity
end PartialRead
