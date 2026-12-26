import Std.Tactic

/- Count minimal completions of one fixed partial permutation. Edges
   form an abstract alphabet. Every member of A lists one t-set once,
   in a canonical order. Good D means that adding D already suffices.
   The implication from a spread residual law to Good is a hypothesis. -/
namespace ClosedCount

variable {E : Type} [DecidableEq E]
abbrev Family (E : Type) := List (List E)

def fiber (A : Family E) (D : List E) : Family E :=
  A.filter fun a => D.all fun e => e ∈ a

def count (A : Family E) (D : List E) := (fiber A D).length

theorem memFiber {A : Family E} {D a : List E} :
    a ∈ fiber A D ↔ a ∈ A ∧ D ⊆ a := by
  simp [fiber]
  exact fun _ => ⟨fun h {_} hx => h _ hx, fun h _ hx => h hx⟩

private theorem cardMono {xs ys : List E} (nd : xs.Nodup) (sub : xs ⊆ ys) :
    xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    have hx : x ∈ ys := sub (by simp)
    obtain ⟨miss, ok⟩ := List.nodup_cons.mp nd
    have tail : xs ⊆ ys.erase x := by
      intro y hy
      have ne : y ≠ x := by intro eq; exact miss (eq ▸ hy)
      exact (List.mem_erase_of_ne ne).mpr (sub (List.mem_cons_of_mem x hy))
    have h := ih ok tail
    rw [List.length_erase_of_mem hx] at h
    have := List.length_pos_of_mem hx
    simp only [List.length_cons]
    omega

structure Minimal (A : Family E) (t : Nat) (Good : List E → Prop) : Prop where
  distinct : A.Nodup
  size : ∀ a ∈ A, a.length = t
  canonical : ∀ a ∈ A, ∀ b ∈ A, a ⊆ b → a = b
  proper : ∀ a ∈ A, ∀ D, D ⊆ a → D.length < t → ¬ Good D

variable {A : Family E} {t q : Nat} {Good : List E → Prop}

theorem terminal (fam : Minimal A t Good) (D : List E) (nd : D.Nodup)
    (large : t ≤ D.length) : count A D ≤ 1 := by
  have uniq (a : List E) (ha : a ∈ fiber A D) (b : List E)
      (hb : b ∈ fiber A D) : a = b := by
    obtain ⟨ma, sa⟩ := memFiber.mp ha
    obtain ⟨mb, sb⟩ := memFiber.mp hb
    apply fam.canonical a ma b mb
    intro e he
    apply sb
    apply Classical.byContradiction
    intro fresh
    have len := cardMono (List.nodup_cons.mpr ⟨fresh, nd⟩)
      (List.cons_subset.mpr ⟨he, sa⟩)
    rw [List.length_cons, fam.size a ma] at len
    omega
  have ok : (fiber A D).Nodup := List.filter_sublist.nodup fam.distinct
  unfold count
  generalize fiber A D = f at *
  cases f with
  | nil => simp
  | cons a rest =>
    cases rest with
    | nil => simp
    | cons b tail =>
      have eq := uniq a (by simp) b (by simp)
      exact False.elim ((List.nodup_cons.mp ok).1 (by simp [eq]))

/-- Squared form with q = n^3. The tail lists extra edges disjoint from D. -/
def Spread (A : Family E) (q : Nat) (D : List E) : Prop :=
  ∀ B : List E, (D ++ B).Nodup →
    count A (D ++ B) ^ 2 * q ^ B.length ≤ count A D ^ 2

def CloseSpread (A : Family E) (t q : Nat) (Good : List E → Prop) : Prop :=
  ∀ D : List E, D.Nodup → D.length < t → 0 < count A D →
    Spread A q D → Good D

/-- Downward induction on rank proves the bound at all contexts.
    An overfull fiber would itself be spread by the deeper bounds. -/
theorem bound (fam : Minimal A t Good) (closed : CloseSpread A t q Good)
    (fuel : Nat) (D : List E) (nd : D.Nodup) (room : t - D.length ≤ fuel) :
    count A D ^ 2 ≤ q ^ (t - D.length) := by
  induction fuel using Nat.strongRecOn generalizing D with
  | ind fuel ih =>
    by_cases done : t ≤ D.length
    · rw [Nat.sub_eq_zero_of_le done, Nat.pow_zero]
      simpa using Nat.pow_le_pow_left (terminal fam D nd done) 2
    apply Classical.byContradiction
    intro tooMany
    have pos : 0 < count A D := by
      cases h : count A D with
      | zero => simp [h] at tooMany
      | succ => omega
    obtain ⟨a, ha⟩ := List.exists_mem_of_ne_nil (fiber A D) (List.length_pos_iff.mp pos)
    obtain ⟨ma, sa⟩ := memFiber.mp ha
    apply fam.proper a ma D sa (by omega)
    apply closed D nd (by omega) pos
    intro B ok
    by_cases nil : B = []
    · simp [nil]
    by_cases absent : count A (D ++ B) = 0
    · simp [absent]
    obtain ⟨b, hb⟩ := List.exists_mem_of_ne_nil (fiber A (D ++ B))
      (List.length_pos_iff.mp (Nat.pos_of_ne_zero absent))
    obtain ⟨mb, sb⟩ := memFiber.mp hb
    have len := cardMono ok sb
    rw [fam.size b mb, List.length_append] at len
    have more := List.length_pos_iff.mpr nil
    have drop : t - (D ++ B).length < fuel := by simp only [List.length_append]; omega
    have deeper := ih _ drop (D ++ B) ok (Nat.le_refl _)
    apply Nat.le_trans (Nat.mul_le_mul_right _ deeper)
    rw [← Nat.pow_add, List.length_append,
      show t - (D.length + B.length) + B.length = t - D.length by omega]
    exact Nat.le_of_not_ge tooMany

theorem extensionCount (fam : Minimal A t Good) (closed : CloseSpread A t q Good) :
    A.length ^ 2 ≤ q ^ t := by
  have := bound fam closed t [] (by simp) (by simp)
  have all : fiber A [] = A := List.filter_eq_self.mpr (by simp)
  simpa [count, all] using this

end ClosedCount

#print axioms ClosedCount.bound
#print axioms ClosedCount.extensionCount
