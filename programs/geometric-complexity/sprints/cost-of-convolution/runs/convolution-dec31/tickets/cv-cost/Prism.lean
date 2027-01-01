import Std

/- Noncommutative polynomials with natural coefficients, represented by
   lists of words with multiplicity. The geometric identification of the
   prism operation uses Ehrenborg and Readdy, Theorem 4.4. -/
namespace PrismControl

inductive Letter where
  | c | d
deriving DecidableEq

open Letter
abbrev Word := List Letter
abbrev Poly := List Word

def deg : Word → Nat
  | [] => 0
  | c :: w => deg w + 1
  | d :: w => deg w + 2

/-- Leibniz rule with D(c) = 2d and D(d) = cd + dc. -/
def deriv : Word → Poly
  | [] => []
  | c :: w => (d :: w) :: (d :: w) :: (deriv w).map (List.cons c)
  | d :: w => (c :: d :: w) :: (d :: c :: w) :: (deriv w).map (List.cons d)

def expand (w : Word) : Poly := (w ++ [c]) :: deriv w
def prism (p : Poly) : Poly := p.flatMap expand

/-- Every copy of a source word contributes at least one copy of its chosen term. -/
theorem keep {u v : Word} (h : v ∈ expand u) (p : Poly) :
    p.count u ≤ (prism p).count v := by
  induction p with
  | nil => simp
  | cons a p ih =>
    have e : prism (a :: p) = expand a ++ prism p := List.flatMap_cons
    rw [e, List.count_append]
    by_cases he : a = u
    · subst a
      rw [List.count_cons_self]
      have pos := List.count_pos_iff.mpr h
      omega
    · rw [List.count_cons_of_ne he]
      omega

private theorem two {w : Word} (h : d ∈ w) : 2 ≤ deg w := by
  induction w with
  | nil => simp at h
  | cons a w ih =>
    cases a
    · have := ih (by simpa using h)
      simp [deg]
      omega
    · simp [deg]

/-- Reduce one adjacent pair involving a d, skipping any leading run of c's. -/
theorem predecessor (w : Word) (hd : d ∈ w) (hw : 3 ≤ deg w) :
    ∃ u : Word, d ∈ u ∧ deg u + 1 = deg w ∧ w ∈ deriv u := by
  induction w with
  | nil => simp at hd
  | cons a w ih =>
    cases w with
    | nil => cases a <;> simp [deg] at hw
    | cons b t =>
      cases a <;> cases b
      · have ht : d ∈ t := by simpa using hd
        have ht' := two ht
        obtain ⟨u, hu, he, hm⟩ := ih (by simp [ht]) (by simp [deg, ht'])
        refine ⟨c :: u, by simp [hu], by simp [deg, he], ?_⟩
        exact List.mem_cons_of_mem _ (List.mem_cons_of_mem _ (List.mem_map_of_mem hm))
      · exact ⟨d :: t, by simp, by simp [deg], by simp [deriv]⟩
      · exact ⟨d :: t, by simp, by simp [deg], by simp [deriv]⟩
      · exact ⟨c :: d :: t, by simp, by simp [deg], by simp [deriv]⟩

/-- Start with a polygon with m+2 vertices, then take k prisms. -/
def control (m : Nat) : Nat → Poly
  | 0 => [c, c] :: List.replicate m [d]
  | k + 1 => prism (control m k)

theorem lower (m k : Nat) (w : Word) (hd : d ∈ w) (hw : deg w = k + 2) :
    m ≤ (control m k).count w := by
  induction k generalizing w with
  | zero =>
    have h : w = [d] := by
      cases w with
      | nil => simp at hd
      | cons a w =>
        cases a
        · have ht := two (w := w) (by simpa using hd)
          simp [deg] at hw
          omega
        · cases w with
          | nil => rfl
          | cons b t => cases b <;> simp [deg] at hw
    subst w
    simp [control, List.count_replicate]
  | succ k ih =>
    obtain ⟨u, hu, he, hm⟩ := predecessor w hd (by omega)
    exact Nat.le_trans (ih u hu (by omega))
      (keep (u := u) (v := w) (List.mem_cons_of_mem _ hm) (control m k))

#print axioms predecessor
#print axioms keep
#print axioms lower

end PrismControl
