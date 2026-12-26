import Std.Tactic

/- Finite rank orders and the two kinds of comparison used in the
   weighted-slot obstruction. Indices of the order start at zero.
   The prefix lengths, and the rank of a point, start at one. -/
namespace RankSlot
variable {X : Type}

abbrev Word (X : Type) := X → Bool
def initial (o : Nat → X) : Nat → List X
  | 0 => []
  | d+1 => initial o d ++ [o d]

def hits (w : Word X) (l : List X) : Nat := (l.filter w).length
def cnt (o : Nat → X) (w : Word X) (d : Nat) := hits w (initial o d)

def Respects (o : Nat → X) (m : Nat) (f : Word X → Bool) : Prop :=
  ∀ w n, (∀ d, 1 ≤ d → d ≤ m → cnt o w d ≤ cnt o n d) →
    f w = true → f n = true

/-- Weight of the first n bits. -/
def weight (o : Nat → X) (a : Nat → Nat) (w : Word X) : Nat → Nat
  | 0 => 0
  | n+1 => weight o a w n + a n * (w (o n)).toNat

def drops (o : Nat → X) (a : Nat → Nat) (w : Word X) : Nat → Nat
  | 0 => 0
  | n+1 => drops o a w n + (a n - a (n+1)) * cnt o w (n+1)

theorem telescope (o : Nat → X) (a : Nat → Nat) (w : Word X) (m : Nat)
    (dec : ∀ i, i < m → a (i+1) ≤ a i) :
    weight o a w m = drops o a w m + a m * cnt o w m := by
  induction m with
  | zero => simp [weight, drops, cnt, hits, initial]
  | succ n ih =>
    have next : cnt o w (n+1) = cnt o w n + (w (o n)).toNat := by
      cases h : w (o n) <;> simp [cnt, hits, initial, h]
    rw [weight, drops, ih (fun i hi => dec i (by omega)),
      Nat.add_assoc, Nat.add_assoc, ← Nat.add_mul, Nat.sub_add_cancel (dec n (by omega)),
      ← Nat.mul_add, ← next]

theorem weighted (o : Nat → X) (a : Nat → Nat) (m b : Nat)
    (dec : ∀ i, i < m → a (i+1) ≤ a i) (last : a m = 0) :
    Respects o m (fun w => decide (b ≤ weight o a w m)) := by
  intro w n dom
  simp only [decide_eq_true_eq, telescope o a _ m dec, last, Nat.zero_mul, Nat.add_zero]
  have cmp : ∀ i, i ≤ m → drops o a w i ≤ drops o a n i := by
    intro i
    induction i with
    | zero => exact fun _ => Nat.le_refl _
    | succ i ih =>
      intro le
      exact Nat.add_le_add (ih (by omega)) (Nat.mul_le_mul_left _ (dom _ (by omega) le))
  exact fun yes => Nat.le_trans yes (cmp m (Nat.le_refl _))

theorem includeHits (w n : Word X) (l : List X)
    (incl : ∀ y ∈ l, w y = true → n y = true) : hits w l ≤ hits n l := by
  induction l with
  | nil => exact Nat.le_refl _
  | cons x xs ih =>
    have tail := ih fun y hy => incl y (by simp [hy])
    have head := incl x (by simp)
    unfold hits at *
    cases hw : w x <;> cases hn : n x <;> simp_all <;> omega

theorem initial_mono (o : Nat → X) (i d : Nat) (le : i ≤ d) :
    initial o i <+: initial o d := by
  induction d with
  | zero => simp [show i = 0 by omega]
  | succ d ih =>
    by_cases h : i = d + 1
    · simp [h]
    exact (ih (by omega)).trans ⟨[o d], rfl⟩

theorem cnt_mono (o : Nat → X) (w : Word X) (i d : Nat) (le : i ≤ d) :
    cnt o w i ≤ cnt o w d := by
  obtain ⟨tail, eq⟩ := initial_mono o i d le
  unfold cnt hits
  rw [← eq, List.filter_append, List.length_append]
  omega

structure Slot (X : Type) where
  m : Nat
  order : Nat → X
  bit : Word X → Bool
  inc : Respects order m bit

structure Bounds where
  low : Nat → Nat
  high : Nat → Nat
  gap : ∀ d, low d ≤ high d

namespace Slot
variable (s : Slot X) (b : Bounds)
def sparse (w : Word X) (T : Nat) : Prop :=
  ∀ d, T ≤ d → d ≤ s.m → cnt s.order w d ≤ b.low d
def dense (w : Word X) (T : Nat) : Prop :=
  ∀ d, T ≤ d → d ≤ s.m → b.high d ≤ cnt s.order w d
def needs (T : Nat) : Prop :=
  ∀ w, s.sparse b w T → s.bit w = true → w (s.order 0) = true
def enough (T : Nat) : Prop :=
  ∀ w, s.dense b w T → w (s.order 0) = true → s.bit w = true
def guard (T : Nat) : Prop := s.needs b T ∧ s.enough b T

theorem guard_mono (i j : Nat) (le : i ≤ j) (ok : s.guard b j) : s.guard b i := by
  exact ⟨fun w hw => ok.1 w fun d hd => hw d (Nat.le_trans le hd),
         fun w hw => ok.2 w fun d hd => hw d (Nat.le_trans le hd)⟩

/-- Reserved slot. If the top is in the witness, exclude a background
    deficit on prefixes reaching both the cutoff and the hole. -/
def reserved (w R : Word X) (x : X) (T : Nat) : Prop :=
  x ≠ s.order 0 ∧ s.guard b T ∧ s.sparse b w T ∧
    (w (s.order 0) = true → ∀ d, T ≤ d → d ≤ s.m → x ∈ initial s.order d →
      b.high d ≤ cnt s.order R d)

theorem keepReserved (w R n : Word X) (x : X) (T : Nat)
    (hole : ∀ y, w y = true → y ≠ x → n y = true)
    (back : ∀ y, R y = true → n y = true)
    (ok : s.reserved b w R x T) : s.bit w = true → s.bit n = true := by
  rintro yes
  obtain ⟨ne, ⟨need, enoughTop⟩, sp, covered⟩ := ok
  have top := need w sp yes
  have density : ∀ d, T ≤ d → d ≤ s.m → x ∈ initial s.order d →
      b.high d ≤ cnt s.order n d := fun d hd hm hx =>
    Nat.le_trans (covered top d hd hm hx)
      (includeHits R n _ fun y _ => back y)
  by_cases early : x ∈ initial s.order T
  · apply enoughTop n _ (hole _ top (Ne.symm ne))
    intro d hd hm
    exact density d hd hm ((initial_mono _ _ _ hd).subset early)
  apply s.inc w n _ yes
  intro d _ hm
  by_cases has : x ∈ initial s.order d
  · have later : T ≤ d := by
      apply Classical.byContradiction
      intro h
      exact early ((initial_mono _ _ _ (show d ≤ T by omega)).subset has)
    exact Nat.le_trans (sp d later hm)
      (Nat.le_trans (b.gap d) (density d later hm has))
  exact includeHits w n _ fun y hy wy => hole y wy (fun e => has (e ▸ hy))

/-- For each listed position the local test uses the background only.
    The high count from T to D may ignore the top as in the application. -/
def test (R : Word X) (x : X) (T D : Nat) : Prop :=
  (x ≠ s.order 0 → ∀ d, 1 ≤ d → d ≤ D → x ∈ initial s.order d →
    1 ≤ cnt s.order R d) ∧
  (x = s.order 0 → ¬ s.needs b T →
    (∀ d, d < T → ∀ y ∈ initial s.order d, y ≠ x → R y = true) ∧
    (∀ d, T ≤ d → d ≤ D → b.high d ≤ cnt s.order R d))

def sampled (w R : Word X) (x : X) (T D : Nat) : Prop :=
  1 ≤ T ∧ T ≤ D ∧ (x = s.order 0 → ¬s.guard b T) ∧ s.test b R x T D ∧
  (x ∈ initial s.order D → cnt s.order w D ≤ 1) ∧ s.sparse b w D ∧ s.dense b R D

theorem keepSampled (w R n : Word X) (x : X) (T D : Nat)
    (hole : ∀ y, w y = true → y ≠ x → n y = true)
    (back : ∀ y, R y = true → n y = true)
    (ok : s.sampled b w R x T D) : s.bit w = true → s.bit n = true := by
  classical
  intro yes
  obtain ⟨start, stop, eligible, ⟨hit, fallback⟩, pair, sp, rich⟩ := ok
  have lift := fun d => includeHits R n (initial s.order d) fun y _ => back y
  have large : ∀ d, D ≤ d → d ≤ s.m → cnt s.order w d ≤ cnt s.order n d :=
    fun d hd hm => Nat.le_trans (sp d hd hm)
      (Nat.le_trans (b.gap d) (Nat.le_trans (rich d hd hm) (lift d)))
  by_cases top : x = s.order 0
  · by_cases need : s.needs b T
    · have h : ¬s.enough b T := fun sufficient => eligible top ⟨need, sufficient⟩
      unfold enough at h
      simp only [Classical.not_forall, Classical.not_imp] at h
      obtain ⟨v, dv, hv, no⟩ := h
      apply False.elim
      apply no
      apply s.inc w v _ yes
      intro d hd hm
      by_cases small : d ≤ D
      · have hx : x ∈ initial s.order D :=
          (initial_mono _ _ _ (show 1 ≤ D by omega)).subset (by simp [top, initial])
        have lo : 1 ≤ cnt s.order v 1 := by simp [cnt, hits, initial, hv]
        exact Nat.le_trans (cnt_mono _ _ _ _ small)
          (Nat.le_trans (pair hx) (Nat.le_trans lo (cnt_mono _ _ _ _ hd)))
      exact Nat.le_trans (sp d (by omega) hm) (Nat.le_trans (b.gap _) (dv d (by omega) hm))
    obtain ⟨filled, block⟩ := fallback top need
    unfold needs at need
    simp only [Classical.not_forall, Classical.not_imp] at need
    obtain ⟨v, sv, pass, absent⟩ := need
    apply s.inc v n _ pass
    intro d _ hm
    by_cases short : d < T
    · apply includeHits
      intro y hy vy
      exact back y (filled d short y hy (by rintro rfl; exact absent (top ▸ vy)))
    have high : b.high d ≤ cnt s.order R d := by
      by_cases hd : d ≤ D
      · exact block d (by omega) hd
      exact rich d (by omega) hm
    exact Nat.le_trans (sv d (by omega) hm) (Nat.le_trans (b.gap _) (Nat.le_trans high (lift d)))
  apply s.inc w n _ yes
  intro d hd hm
  by_cases small : d ≤ D
  · by_cases has : x ∈ initial s.order d
    · have hx := (initial_mono _ _ _ small).subset has
      exact Nat.le_trans (cnt_mono _ _ _ _ small)
        (Nat.le_trans (pair hx) (Nat.le_trans (hit top d hd small has) (lift d)))
    exact includeHits w n _ fun y hy wy => hole y wy (fun e => has (e ▸ hy))
  exact large d (by omega) hm
end Slot

#print axioms telescope
#print axioms weighted
#print axioms Slot.guard_mono
#print axioms Slot.keepReserved
#print axioms Slot.keepSampled
end RankSlot
