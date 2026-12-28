import Std

/-!
Local lemmas for first movements. The support choices and the list of nearby
rows are hypotheses. No probability or machine counting is formalized here.
-/
namespace FirstMove

-- A write survives stays at the neighboring cell. The first opposite
-- movement comes back to that write, irrespective of the neighbor's contents.
theorem returnRead {s p q : Int} {mem : Int → Nat} {v observed : Nat}
    (dir : s = -1 ∨ s = 1) (position : q = p+s)
    (survives : mem p = v) (successor : observed = mem (q-s)) :
    p ≠ q ∧ observed = v := by
  have eq : q-s = p := by omega
  exact ⟨by omega, by rw [successor, eq, survives]⟩

theorem permSum {a b : List Nat} (h : a.Perm b) : a.sum = b.sum := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp only [List.sum_cons, ih]
  | swap => simp only [List.sum_cons]; omega
  | trans _ _ h1 h2 => exact h1.trans h2

-- Ranks are distinct for distinct choices. Include the unused label last.
theorem score {I : Type} (tapes : List I) (a b : I → Nat) (rank : Nat → Nat)
    (minimizes : ∀ t ∈ tapes, a t = b t ∨ rank (a t) < rank (b t)) :
    tapes.map a = tapes.map b ∨
      (tapes.map (rank ∘ a)).sum < (tapes.map (rank ∘ b)).sum := by
  induction tapes with
  | nil => exact .inl rfl
  | cons t ts ih =>
    have head := minimizes t (by simp)
    have tail := ih (fun i hi => minimizes i (List.mem_cons_of_mem _ hi))
    simp only [List.map_cons, List.sum_cons, Function.comp_apply]
    rcases tail with eq | lt
    · have e : (ts.map (rank ∘ a)).sum = (ts.map (rank ∘ b)).sum := by
        simpa only [List.map_map] using congrArg (fun l : List Nat => (l.map rank).sum) eq
      rcases head with same | less
      · exact .inl (by rw [same, eq])
      · exact .inr (by omega)
    · right
      rcases head with same | less
      · rw [same]; omega
      · omega

-- A second order with the same counts must choose the very same rows.
theorem firstByCounts {I : Type} (tapes : List I) (a b : I → Nat) (rank : Nat → Nat)
    (minimizes : ∀ t ∈ tapes, a t = b t ∨ rank (a t) < rank (b t))
    (counts : ∀ i, (tapes.map a).count i = (tapes.map b).count i) :
    tapes.map a = tapes.map b := by
  have h := permSum ((List.perm_iff_count.mpr counts).map rank)
  simp only [List.map_map] at h
  exact (score tapes a b rank minimizes).resolve_right (by omega)

-- Index rows by Nat. Each letter below can itself be a whole read block.
-- Among nearby rows agreeing on later blocks, split by the current block.
-- Charge all but the child retaining the old minimum to their new minima.
variable {A : Type} (letters : Nat → Nat → A) (near : Nat → Prop)

def Charge (i : Nat) (value : A) (r : Nat) : Prop :=
  near r ∧ letters r i = value ∧
  (∀ s, near s → (∀ j, i ≤ j → letters s j = letters r j) → r ≤ s) ∧
  (∃ s, near s ∧ s < r ∧ ∀ j, i < j → letters s j = letters r j)

theorem oneLevel {i k r : Nat} {a b : A}
    (h : Charge letters near i a r) (g : Charge letters near k b r) : i ≤ k := by
  apply Nat.le_of_not_gt
  intro hki
  obtain ⟨s, ns, lt, eq⟩ := g.2.2.2
  exact (Nat.not_le_of_gt lt) (h.2.2.1 s ns (fun j hj => eq j (by omega)))

theorem chargeUnique {i k r : Nat} {a b : A}
    (h : Charge letters near i a r) (g : Charge letters near k b r) :
    i = k ∧ a = b := by
  have e := Nat.le_antisymm (oneLevel letters near h g) (oneLevel letters near g h)
  subst k
  exact ⟨rfl, h.2.1.symm.trans g.2.1⟩

#print axioms returnRead
#print axioms firstByCounts
#print axioms chargeUnique
end FirstMove
