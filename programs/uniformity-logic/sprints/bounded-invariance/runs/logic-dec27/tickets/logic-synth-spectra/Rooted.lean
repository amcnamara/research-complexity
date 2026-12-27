import Std

/- A certificate for membership in a rooted component in forests.md.
   T goes from a parent to a child. Branching away from L is unrestricted. -/
namespace ForestCertificate
variable {α : Type} {T : α → α → Prop} {L : α → Prop}

inductive Rooted (T : α → α → Prop) : α → Prop
  | root {x} (none : ∀ z, ¬ T z x) : Rooted T x
  | next {x y} (prior : Rooted T x) (edge : T x y) : Rooted T y

def Closed (T : α → α → Prop) (L : α → Prop) : Prop :=
  ∀ ⦃x y⦄, T x y → L y → L x

def UniqueChild (T : α → α → Prop) (L : α → Prop) : Prop :=
  ∀ ⦃x y z⦄, T x y → T x z → L y → L z → y = z

def Last (T : α → α → Prop) (L : α → Prop) (x : α) : Prop :=
  L x ∧ ∀ z, T x z → ¬ L z

def DepthToEnd (T : α → α → Prop) (L : α → Prop) : Nat → α → Prop
  | 0, x => Last T L x
  | d+1, x => L x ∧ ∃ y, T x y ∧ DepthToEnd T L d y

theorem marked {d : Nat} {x : α} (h : DepthToEnd T L d x) : L x := by
  cases d with
  | zero => exact h.1
  | succ => exact h.1

theorem uniqueDepth (un : UniqueChild T L) {d e : Nat} {x : α}
    (h : DepthToEnd T L d x) (k : DepthToEnd T L e x) : d = e := by
  induction d generalizing e x with
  | zero =>
    cases e with
    | zero => rfl
    | succ =>
      obtain ⟨y, edge, rest⟩ := k.2
      exact (h.2 y edge (marked rest)).elim
  | succ d ih =>
    obtain ⟨y, edge, rest⟩ := h.2
    cases e with
    | zero => exact (k.2 y edge (marked rest)).elim
    | succ =>
      obtain ⟨z, edge', rest'⟩ := k.2
      have eq := un edge edge' (marked rest) (marked rest')
      subst z
      exact congrArg Nat.succ (ih rest rest')

theorem bound (un : UniqueChild T L) (vs : List α) :
    ∃ N : Nat, ∀ x ∈ vs, ∀ d, DepthToEnd T L d x → d ≤ N := by
  induction vs with
  | nil => exact ⟨0, by simp⟩
  | cons v tail ih =>
    obtain ⟨N, hb⟩ := ih
    by_cases hv : ∃ d, DepthToEnd T L d v
    · obtain ⟨e, he⟩ := hv
      refine ⟨N+e, ?_⟩
      intro x hx d hd
      rcases List.mem_cons.mp hx with rfl | ht
      · have := uniqueDepth un hd he
        omega
      · have := hb x ht d hd
        omega
    · refine ⟨N, ?_⟩
      intro x hx d hd
      rcases List.mem_cons.mp hx with rfl | ht
      · exact (hv ⟨d, hd⟩).elim
      · exact hb x ht d hd

theorem sound (vs : List α) (cover : ∀ x, x ∈ vs) {z : α}
    (cl : Closed T L) (un : UniqueChild T L) (last : Last T L z) : Rooted T z := by
  by_cases hz : Rooted T z
  · exact hz
  have walk : ∀ d, ∃ x, DepthToEnd T L d x ∧ ¬ Rooted T x := by
    intro d
    induction d with
    | zero => exact ⟨z, last, hz⟩
    | succ d ih =>
      obtain ⟨x, hd, hnr⟩ := ih
      by_cases prev : ∃ y, T y x
      · obtain ⟨y, hy⟩ := prev
        exact ⟨y, ⟨cl hy (marked hd), x, hy, hd⟩, fun r => hnr (.next r hy)⟩
      · exact (hnr (.root fun y edge => prev ⟨y, edge⟩)).elim
  obtain ⟨N, hb⟩ := bound un vs
  obtain ⟨x, hd, _⟩ := walk (N+1)
  have := hb x (cover x) _ hd
  omega

theorem complete (parent : ∀ ⦃x y z⦄, T x z → T y z → x = y) {z : α}
    (rz : Rooted T z) : ∃ L, Closed T L ∧ UniqueChild T L ∧ Last T L z := by
  induction rz with
  | @root x none =>
    refine ⟨fun z => z = x, ?_, ?_, rfl, ?_⟩
    · intro a b hab hb
      exact (none a (hb ▸ hab)).elim
    · intro a b c _ _ hb hc
      exact hb.trans hc.symm
    · intro y edge hy
      exact none x (hy ▸ edge)
  | @next x y _ edge ih =>
    obtain ⟨L, cl, un, hx, terminal⟩ := ih
    have fresh := terminal y edge
    refine ⟨fun z => L z ∨ z = y, ?_, ?_, Or.inr rfl, ?_⟩
    · intro a b hab hb
      rcases hb with hb | rfl
      · exact Or.inl (cl hab hb)
      · exact Or.inl ((parent edge hab) ▸ hx)
    · intro a b c hab hac hb hc
      rcases hb with hb | rfl <;> rcases hc with hc | rfl
      · exact un hab hac hb hc
      · exact (terminal b ((parent hac edge) ▸ hab) hb).elim
      · exact (terminal c ((parent hab edge) ▸ hac) hc).elim
      · rfl
    · intro w hw hw'
      rcases hw' with hw' | rfl
      · exact fresh (cl hw hw')
      · exact fresh ((parent edge hw) ▸ hx)

#print axioms sound
#print axioms complete
end ForestCertificate
