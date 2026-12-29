import Std

/- Exact mutual edges from local checks at the two ends. A failed predicate
   is incompatible with mutuality regardless of every auxiliary bit. -/
namespace SimplexGuards

variable {X J : Type}

structure State (X J : Type) where
  data : X
  left : J → Bool
  right : J → Bool

def clean (x : X) : State X J := ⟨x, fun _ => false, fun _ => false⟩
def test (ok bit : Bool) : Bool := !ok && !bit

theorem fixed (ok bit : Bool) (h : test ok bit = bit) :
    ok = true ∧ bit = false := by
  cases ok <;> cases bit <;> simp_all [test]

def forward (s : X → X) (v : X → J → Bool) (a : State X J) : State X J :=
  ⟨s a.data, fun j => test (v a.data j) (a.left j), a.right⟩
def backward (p : X → X) (v : X → J → Bool) (b : State X J) : State X J :=
  ⟨p b.data, b.left, fun j => test (v b.data j) (b.right j)⟩

theorem eq_clean (a : State X J) (hl : a.left = fun _ => false)
    (hr : a.right = fun _ => false) : a = clean a.data := by
  change State.mk a.data a.left a.right = _
  rw [hl, hr]
  rfl

theorem mutual_iff (s p : X → X) (v : X → J → Bool) (a b : State X J) :
    forward s v a = b ∧ backward p v b = a ↔
      s a.data = b.data ∧ p b.data = a.data ∧
      (∀ j, v a.data j = true) ∧ (∀ j, v b.data j = true) ∧
      a = clean a.data ∧ b = clean b.data := by
  constructor
  · rintro ⟨f, g⟩
    have l := congrArg State.left g
    have r := congrArg State.right f
    change b.left = a.left at l
    change a.right = b.right at r
    have hl (j : J) := fixed (v a.data j) (a.left j)
      (congrFun ((congrArg State.left f).trans l) j)
    have hr (j : J) := fixed (v b.data j) (b.right j)
      (congrFun ((congrArg State.right g).trans r) j)
    refine ⟨congrArg State.data f, congrArg State.data g,
      fun j => (hl j).1, fun j => (hr j).1, ?_, ?_⟩
    · exact eq_clean a
        (funext fun j => (hl j).2) (r.trans (funext fun j => (hr j).2))
    · exact eq_clean b
        (l.trans (funext fun j => (hl j).2)) (funext fun j => (hr j).2)
  · rintro ⟨f, g, va, vb, ca, cb⟩
    rw [ca, cb]
    simp [forward, backward, clean, test, f, g, va, vb]

#print axioms mutual_iff
end SimplexGuards
