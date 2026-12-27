import Std

/- Each entry is a batch. Each coordinate counts reference departures
   lost if we vary the batch. The collision hypothesis is supplied by
   encoding the cardinality and all coordinate sums in d bits. -/
namespace SharedBatches

variable {α ι : Type}

def cost (w : ι → α → Nat) (i : ι) : List α → Nat
  | [] => 0
  | x :: xs => w i x + cost w i xs

theorem cat (w : ι → α → Nat) (i : ι) (a b : List α) :
    cost w i (a ++ b) = cost w i a + cost w i b := by
  induction a with
  | nil => simp [cost]
  | cons x xs ih => simp [cost, ih, Nat.add_assoc]

theorem perm (w : ι → α → Nat) (i : ι) {a b : List α}
    (h : a.Perm b) : cost w i a = cost w i b := by
  induction h with
  | nil => rfl
  | cons x _ ih => simp [cost, ih]
  | swap x y _ => simp only [cost]; omega
  | trans _ _ h₁ h₂ => exact h₁.trans h₂

def Split (w : ι → α → Nat) (xs : List α) : Prop :=
  ∃ a b r : List α, xs.Perm (a ++ b ++ r) ∧ 0 < a.length ∧
    a.length = b.length ∧ ∀ i, cost w i a = cost w i b

/-- Removing equal signatures costs at most d unpaired entries in total.
    A common choice of kept batches works in every coordinate. -/
theorem thin (w : ι → α → Nat) (base : List α) (d : Nat)
    (collision : ∀ xs tail : List α, base.Perm (xs ++ tail) →
      d < xs.length → Split w xs)
    (xs tail : List α) (part : base.Perm (xs ++ tail)) :
    ∃ keep drop : List α, xs.Perm (keep ++ drop) ∧
      xs.length ≤ 2 * keep.length + d ∧
      ∀ i, 2 * cost w i keep ≤ cost w i xs := by
  by_cases h : xs.length ≤ d
  · exact ⟨[], xs, by simp, by simp [h], by simp [cost]⟩
  obtain ⟨a,b,r,p,pos,same,eq⟩ := collision xs tail part (by omega)
  have size := p.length_eq
  simp only [List.length_append] at size
  have smaller : r.length < xs.length := by omega
  have rest : base.Perm (r ++ ((a ++ b) ++ tail)) := by
    have swap : (a ++ b ++ r).Perm (r ++ (a ++ b)) := List.perm_append_comm
    have t := part.trans ((p.trans swap).append_right tail)
    simpa only [List.append_assoc] using t
  obtain ⟨k,j,split,large,light⟩ := thin w base d collision r _ rest
  refine ⟨a ++ k, b ++ j, ?_, ?_, ?_⟩
  · have swap : (b ++ k).Perm (k ++ b) := List.perm_append_comm
    have t := ((swap.append_right j).append_left a)
    apply (p.trans (split.append_left (a ++ b))).trans
    simpa only [List.append_assoc] using t
  · rw [List.length_append]
    omega
  · intro i
    rw [perm w i p, cat, cat, cat, eq i]
    have := light i
    omega
termination_by xs.length

theorem departures {lost total r : Nat} (stop : total = 2*r)
    (half : 2*lost ≤ total) : r ≤ total - lost := by omega

#print axioms thin
#print axioms departures
end SharedBatches
