import Std

namespace DoubleMix

-- Support and probe incidence are those of the record used at each step.
structure Stitch (V : Type) where
  support : Nat → V → Prop
  asks : Nat → V → Prop
  fixed : Nat → V → Prop
  right : ∀ i j v, i < j → support i v → asks j v →
    fixed (i+1) v ∧ support (i+1) v
  left : ∀ i j v, j < i → support i v → asks j v →
    fixed i v ∧ support (i-1) v

variable {V : Type} (p : Stitch V)

-- A field recorded whenever all its required labels are fixed must
-- propagate even when the second occurrence is a negative probe.
theorem carry {α : Type} (field : Nat → α) (need : V → Prop)
    (adj : ∀ k, (∀ v, need v → p.fixed (k+1) v) → field k = field (k+1))
    (i j : Nat) (start : ∀ v, need v → p.support i v)
    (dest : ∀ v, need v → p.asks j v) : field i = field j := by
  have h : ∀ n k, k - j + (j - k) ≤ n → (∀ v, need v → p.support k v) →
      field k = field j := by
    intro n
    induction n with
    | zero =>
      intro k le _
      rw [show k = j by omega]
    | succ n ih =>
      intro k le supp
      rcases Nat.lt_trichotomy k j with lt | e | gt
      · have step := fun v (hv : need v) =>
          p.right k j v lt (supp v hv) (dest v hv)
        exact (adj k (fun v hv => (step v hv).1)).trans
          (ih (k+1) (by omega) (fun v hv => (step v hv).2))
      · rw [e]
      · have step := fun v (hv : need v) =>
          p.left k j v gt (supp v hv) (dest v hv)
        have eq := adj (k-1) (by
          rw [show k-1+1 = k by omega]
          exact fun v hv => (step v hv).1)
        rw [show k-1+1 = k by omega] at eq
        exact eq.symm.trans (ih (k-1) (by omega) (fun v hv => (step v hv).2))
  exact h _ i (Nat.le_refl _) start

theorem consistent (keys : List V) (bit : Nat → Bool)
    (table : ∀ k, (∀ v, v ∈ keys → p.fixed (k+1) v) → bit k = bit (k+1))
    (i j : Nat) (start : ∀ v, v ∈ keys → p.support i v)
    (dest : ∀ v, v ∈ keys → p.asks j v)
    (yes : bit i = true) (no : bit j = false) : False := by
  have same := carry p bit (fun v => v ∈ keys) table i j start dest
  simp [yes, no] at same

abbrev Span := Nat × Nat

-- Cut m precedes textual step m. The checks below are local checks
-- in the reconstructed chronological computation, not in generation order.
theorem crosses (v : V) (time : Nat → Nat) (stamp : Nat → Span)
    (sync : ∀ k, p.fixed (k+1) v → stamp k = stamp (k+1))
    (live : Nat → V → Span → Prop)
    (advance : ∀ t u, live t v u → t < u.2 → live (t+1) v u)
    (i j m : Nat) (source : p.support i v) (mention : p.asks j v)
    (enter : time i < (stamp i).2 → live (time i+1) v (stamp i))
    (incl : time j ≤ (stamp j).2)
    (before : time i < m) (after : m ≤ time j) :
    live m v (stamp i) := by
  have eq := carry p stamp (fun a => a = v)
    (fun k all => sync k (all v rfl)) i j
    (fun w e => e.symm ▸ source) (fun w e => e.symm ▸ mention)
  rw [← eq] at incl
  induction m with
  | zero => omega
  | succ m ih =>
    by_cases h : time i = m
    · rw [← h]
      exact enter (by omega)
    exact advance m _ (ih (by omega) (by omega)) (by omega)

theorem countSplits (active : List V) (splits : List V) (distinct : splits.Nodup)
    (charge : ∀ v ∈ splits, v ∈ active) : splits.length ≤ active.length := by
  classical
  induction splits generalizing active with
  | nil => simp
  | cons v vs ih =>
    obtain ⟨fresh, nd⟩ := List.nodup_cons.mp distinct
    have mem := charge v (.head _)
    have rem := ih (active.erase v) nd (fun u hu =>
      (List.mem_erase_of_ne (show u ≠ v from fun e => fresh (e ▸ hu))).2
        (charge u (List.mem_cons_of_mem v hu)))
    rw [List.length_erase_of_mem mem] at rem
    rw [List.length_cons]
    have := List.length_pos_of_mem mem
    omega

-- The second partition cannot reach B fixed labels.
theorem budget (w d B s : Nat) (small : 2*d + B ≤ s)
    (large : w+2*s+1 < s*B)
    (mass : 3*s*B ≤ w+2*s+1+s*B+2*d*B+B*B) : False := by
  have h := Nat.mul_le_mul_right B small
  rw [Nat.add_mul] at h
  rw [Nat.mul_assoc 3 s B] at mass
  omega

#print axioms consistent
#print axioms crosses
#print axioms countSplits
#print axioms budget

end DoubleMix
