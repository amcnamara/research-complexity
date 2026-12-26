import Std

/-! Conditional widening theorem for even.md.
    Graph placement, the paths specified in Witness and the rank axioms
    are external hypotheses. There is no hypothesis about the total size. -/

namespace Widen

variable {G E : Type}

/-- States and additions. Later x y e means x ⊆ y with e still fresh in y.
    r and b are ranks before and after adjoining the demanded vector.
    The two diminishing-return assumptions are rank submodularity. -/
structure Model (G E : Type) where
  add : G → E → G
  ok : G → Prop
  later : G → G → E → Prop
  f : G → Nat
  r : G → Nat
  b : G → Nat
  w : G → Nat
  balance (x) : f x + r x = w x
  mono (x e) : f x ≤ f (add x e)
  modular {x y e} : later x y e → w (add x e) + w y = w x + w (add y e)
  rank {x y e} : later x y e → r x + r (add y e) ≤ r (add x e) + r y
  aug {x y e} : later x y e → b x + b (add y e) ≤ b (add x e) + b y
  yes {x} : ok x → b x = r x
  no {x} : ¬ok x → b x = r x + 1

variable (m : Model G E)

theorem weak {x y e} (h : m.later x y e) :
    m.f (m.add x e) + m.f y ≤ m.f x + m.f (m.add y e) := by
  have := m.rank h
  have eq := m.modular h
  rw [← m.balance, ← m.balance, ← m.balance, ← m.balance] at eq
  omega

theorem strict {x y e} (h : m.later x y e)
    (hx : ¬m.ok x) (he : m.ok (m.add x e)) (hy : m.ok y) :
    m.f (m.add x e) + m.f y + 1 ≤ m.f x + m.f (m.add y e) := by
  have a := m.aug h
  rw [m.no hx, m.yes he, m.yes hy] at a
  have eq := m.modular h
  rw [← m.balance, ← m.balance, ← m.balance, ← m.balance] at eq
  by_cases ht : m.ok (m.add y e)
  · rw [m.yes ht] at a
    omega
  · rw [m.no ht] at a
    omega

/-- Each step satisfies a local predicate, with no numerical step cost assumed. -/
inductive Trace (P : G → E → Prop) : Nat → G → G → Prop where
  | nil (x) : Trace P 0 x x
  | cons {x y e n} : P x e → Trace P n (m.add x e) y → Trace P (n+1) x y

theorem sumTrace {P : G → E → Prop} {n x y} (t : Trace m P n x y)
    (c : Nat) (pay : ∀ u e, P u e → m.f u + c ≤ m.f (m.add u e)) :
    m.f x + n*c ≤ m.f y := by
  induction t with
  | nil => simp
  | @cons x y e n h _ ih =>
    have := pay x e h
    rw [Nat.succ_mul]
    omega

/-- A row switch. The smaller state fails, its repair passes and
    the current state already passes by using the other row edge. -/
def switch (y : G) (e : E) : Prop :=
  ∃ x, m.later x y e ∧ ¬m.ok x ∧ m.ok (m.add x e) ∧ m.ok y

def reserve (B z : Nat) (x : G) (e : E) : Prop :=
  ∃ low, B ≤ m.f low ∧ Trace m (switch m) (z+1) low (m.add x e)

theorem paid {B z x e} (h : reserve m B z x e) :
    B + z + 1 ≤ m.f (m.add x e) := by
  obtain ⟨low, hl, t⟩ := h
  have := sumTrace m t 1 (by
    intro y j h
    obtain ⟨v, hv, hn, ha, hy⟩ := h
    have := strict m hv hn ha hy
    have := m.mono v j
    omega)
  omega

def direct (B z : Nat) (x y : G) (e : E) : Prop :=
  m.later x y e ∧ m.ok (m.add x e) ∧ m.ok y ∧ reserve m B z x e

/-- Single-spoke states of size z, and their possible next spokes.
    An available spoke can also be added after reaching size k, but
    we need the spoke path hypothesis only while z < k. -/
structure Witness (B W D k : Nat) where
  single : Nat → G → Prop
  start : ∃ x, single 0 x
  fail {z x} : z ≤ k → single z x → ¬m.ok x
  line {z x} : z ≤ k → single z x →
    ∃ e top, reserve m B z x e ∧
      Trace m (direct m B z x) (D-z-1) (m.add x e) top ∧ m.f top ≤ B+W
  arms {z x} : z < k → single z x →
    ∃ q e mid top,
      Trace m (fun y j => m.later x y j ∧ single (z+1) (m.add x j)) k x q ∧
      ¬m.ok q ∧
      Trace m (fun y j => (m.later x q j ∧ single (z+1) (m.add x j)) ∧
        m.later q y j ∧ m.ok (m.add q j) ∧ m.ok y) k (m.add q e) mid ∧
      Trace m (fun y j => m.later q y j ∧ m.ok (m.add q j) ∧ m.ok y)
        (D-z-2*k-1) mid top ∧ m.f top ≤ B+W

variable {B W D k : Nat} (H : Witness m B W D k)

theorem lower {z x} (pos : 1 ≤ k) (room : 3*k ≤ D) (small : W < D+k)
    (hz : z ≤ k) (hx : H.single z x) :
    B+z+1 ≤ m.f x := by
  obtain ⟨e, top, first, t, hi⟩ := H.line hz hx
  have h₁ := paid m first
  apply Nat.le_of_not_lt
  intro bad
  have h₂ := sumTrace m t 2 (by
    intro y j step
    obtain ⟨later, yes, now, cost⟩ := step
    have := strict m later (H.fail hz hx) yes now
    have := paid m cost
    omega)
  omega

theorem pairCost {z x} (pos : 1 ≤ k) (room : 3*k ≤ D) (small : W < D+k)
    (hz : z < k) (hx : H.single z x)
    (maximal : ∀ j, H.single (z+1) (m.add x j) → m.f x < m.f (m.add x j)) :
    False := by
  obtain ⟨q, e, mid, top, gs, no, hs, ds, last⟩ := H.arms hz hx
  have first := lower m H pos room small (Nat.le_of_lt hz) hx
  have gain₁ := sumTrace m gs 1 (by
    intro y j h
    have := maximal j h.2
    have := weak m h.1
    omega)
  have directStep := m.mono q e
  have gain₂ := sumTrace m hs 2 (by
    intro y j h
    obtain ⟨⟨earlier, avail⟩, later, alternative, good⟩ := h
    have := maximal j avail
    have := weak m earlier
    have := strict m later no alternative good
    omega)
  have gain₃ := sumTrace m ds 1 (by
    intro y j h
    obtain ⟨later, alternative, good⟩ := h
    have := strict m later no alternative good
    have := m.mono q j
    omega)
  omega

/-- As long as the cost stays at most B+k, either an extra free
    spoke exists or the paired path already forces the desired bound. -/
theorem grow (pos : 1 ≤ k) (room : 3*k ≤ D) (small : W < D+k)
    (z : Nat) (hz : z ≤ k) : ∃ x, H.single z x ∧ m.f x ≤ B+k := by
  induction z with
  | zero =>
    obtain ⟨x, hx⟩ := H.start
    obtain ⟨e, top, _, t, hi⟩ := H.line hz hx
    have initial := m.mono x e
    have bound := sumTrace m t 1 (by
      intro y j h
      obtain ⟨later, alternative, good, _⟩ := h
      have := strict m later (H.fail hz hx) alternative good
      have := m.mono x j
      omega)
    exact ⟨x, hx, by omega⟩
  | succ z ih =>
    obtain ⟨x, hx, bound⟩ := ih (by omega)
    apply Classical.byContradiction
    intro none
    apply pairCost m H pos room small (by omega) hx
    intro j hj
    apply Nat.lt_of_not_ge
    intro h
    exact none ⟨m.add x j, hj, Nat.le_trans h bound⟩

theorem widening (D : Nat) (big : 3 ≤ D) (H : Witness m B W D (D/3)) :
    D + D/3 ≤ W := by
  apply Nat.le_of_not_lt
  intro small
  have pos : 1 ≤ D/3 := by omega
  have room : 3*(D/3) ≤ D := by omega
  obtain ⟨x, hx, bound⟩ := grow m H pos room small (D/3) (Nat.le_refl _)
  have := lower m H pos room small (Nat.le_refl _) hx
  omega

end Widen

#print axioms Widen.strict
#print axioms Widen.lower
#print axioms Widen.widening
