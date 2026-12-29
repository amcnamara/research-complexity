import Std

namespace Census

variable {A : Type}

/-- A decision on zero versus one accepted word. No requirement for two
    or more. A sorted k-tuple of ports is a sublist of the true list. -/
def reply (L : List A) (k : Nat) (test : List A → Bool) (r : Bool) : Prop :=
  let ok := fun xs : List A => xs.Sublist L ∧ xs.length = k ∧ test xs = true
  ((∀ xs, ¬ok xs) → r = false) ∧
    ((∃ xs, ok xs ∧ ∀ ys, ok ys → ys = xs) → r = true)

theorem beyond {L : List A} {k : Nat} {test : List A → Bool} {r : Bool}
    (big : L.length < k) (h : reply L k test r) : r = false := by
  apply h.1
  rintro xs ⟨sub, size, _⟩
  have := sub.length_le
  omega

theorem exact_reply {L : List A} {test : List A → Bool} {r : Bool}
    (h : reply L L.length test r) : r = test L := by
  cases e : test L with
  | false =>
    apply h.1
    rintro xs ⟨sub, size, yes⟩
    rw [sub.eq_of_length size, e] at yes
    contradiction
  | true =>
    apply h.2
    refine ⟨L, ⟨List.Sublist.refl L, rfl, e⟩, ?_⟩
    rintro ys ⟨sub, size, _⟩
    exact sub.eq_of_length size

def largest (flag : Nat → Bool) : Nat → Nat
  | 0 => 0
  | k+1 => if flag (k+1) then k+1 else largest flag k

theorem size_found (L : List A) (flag : Nat → Bool) (cap : Nat)
    (size : L.length ≤ cap)
    (ans : ∀ k, 0 < k → k ≤ cap → reply L k (fun _ => true) (flag k)) :
    largest flag cap = L.length := by
  induction cap with
  | zero => simp [largest]; omega
  | succ k ih =>
    by_cases eq : L.length = k+1
    · have a := ans L.length (by omega) size
      have yes : flag L.length = true := exact_reply a
      rw [eq] at yes
      rw [largest, yes]
      simp [eq]
    · have small : L.length < k+1 := by omega
      rw [largest, beyond small (ans (k+1) (by omega) (by omega))]
      simp only [Bool.false_eq_true, if_false]
      exact ih (by omega) (fun j hj bound => ans j hj (by omega))

/-- Decode any bit of the unique sorted list at the largest yes count.
    At count zero the list is known without testing any of its bits. -/
theorem read_bit (L : List A) (flag bits : Nat → Bool) (test : List A → Bool)
    (cap : Nat) (size : L.length ≤ cap)
    (ans : ∀ k, 0 < k → k ≤ cap → reply L k (fun _ => true) (flag k))
    (data : ∀ k, 0 < k → k ≤ cap → reply L k test (bits k)) :
    (if largest flag cap = 0 then test [] else bits (largest flag cap)) = test L := by
  rw [size_found L flag cap size ans]
  by_cases e : L.length = 0
  · have nil := List.length_eq_zero_iff.mp e
    simp [nil]
  · rw [if_neg e]
    exact exact_reply (data L.length (by omega) size)

end Census

namespace Absence

/-- On the empty input fix a certificate for answer zero. Soundness
    excludes its acceptance on any one-mark alternative. Locality says
    the same certificate is accepted if its trace missed the changed mark. -/
theorem probes (m : Nat) (touched : List Nat)
    (accepts : Nat → Prop)
    (sound : ∀ i, i < m → ¬accepts i)
    (locality : ∀ i, i < m → i ∉ touched → accepts i) :
    m ≤ touched.length := by
  have cover : ∀ i, i < m → i ∈ touched := by
    intro i hi
    apply Classical.byContradiction
    intro missed
    exact sound i hi (locality i hi missed)
  clear sound locality
  induction m generalizing touched with
  | zero => omega
  | succ n ih =>
    have mem := cover n (by omega)
    have sub : ∀ i, i < n → i ∈ touched.erase n := by
      intro i hi
      rw [List.mem_erase_of_ne (by omega : i ≠ n)]
      exact cover i (by omega)
    have lim := ih _ sub
    rw [List.length_erase_of_mem mem] at lim
    have pos : 0 < touched.length := List.length_pos_of_mem mem
    omega

/-- Coverage and sign agreement imply that a half containing the
    common address has a nonzero total in both instances. -/
theorem one_pair (right : Bool) (d e : Int)
    (before : (if right then d else 1-d) ≠ 0)
    (after : (if right then e else 1-e) ≠ 0)
    (unit : d-1 ≤ e ∧ e ≤ d+1) :
    (0 < d ↔ 0 < e) := by
  cases right <;> simp at * <;> omega

end Absence

#print axioms Census.read_bit
#print axioms Absence.probes
#print axioms Absence.one_pair
