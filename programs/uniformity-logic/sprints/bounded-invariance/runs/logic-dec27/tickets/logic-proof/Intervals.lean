import Std

/-! Window counts for finite soundness. A grant at (j,r) means approval
    at index j within r steps. A finite list of indices is used only to
    witness a count. The test can simply enumerate the interval. -/
namespace ApprovalWindows

abbrev Grant := Nat → Nat → Prop
def cap (i m : Nat) : Nat := (i+2)^(2^m)

theorem cap_order {i a b : Nat} : cap i a ≤ cap i b ↔ a ≤ b := by
  unfold cap
  rw [Nat.pow_le_pow_iff_right (by omega : 1 < i+2),
      Nat.pow_le_pow_iff_right (by decide : 1 < 2)]

theorem compose (i a b : Nat) : cap i (a+b) = (cap i a)^(2^b) := by
  unfold cap
  rw [Nat.pow_add, Nat.pow_mul]

def Timely (g : Grant) : Prop :=
  ∃ c k : Nat, ∀ i, ∃ j r, i ≤ j ∧ j ≤ r ∧ r ≤ c * (i+1)^k ∧ g j r

/-- Absorb the unknown polynomial and the gap to the next new index. -/
theorem absorb {g : Grant} (hg : Timely g) :
    ∃ D : Nat, 0 < D ∧ ∀ i, ∃ j r, i ≤ j ∧ j ≤ r ∧ r+3 ≤ cap i D ∧ g j r := by
  obtain ⟨c, k, hc⟩ := hg
  refine ⟨c+3+k, by omega, fun i => ?_⟩
  obtain ⟨j,r,hij,hjr,hr,ha⟩ := hc i
  refine ⟨j,r,hij,hjr,?_,ha⟩
  have hlarge : c+3 ≤ (i+2)^(c+3) :=
    Nat.le_trans (Nat.le_of_lt Nat.lt_two_pow_self) (Nat.pow_le_pow_left (by omega) _)
  have hpos : 0 < (i+1)^k := Nat.pow_pos (Nat.succ_pos _)
  calc
    r+3 ≤ (c+3) * (i+1)^k := by rw [Nat.add_mul]; omega
    _ ≤ (i+2)^(c+3) * (i+2)^k :=
      Nat.mul_le_mul hlarge (Nat.pow_le_pow_left (by omega) _)
    _ = (i+2)^(c+3+k) := (Nat.pow_add _ _ _).symm
    _ ≤ cap i (c+3+k) :=
      Nat.pow_le_pow_right (by omega) (Nat.le_of_lt Nat.lt_two_pow_self)

/-- At a good description, each D additional levels buy a new approval. -/
theorem accumulate {g : Grant} {D : Nat}
    (one : ∀ i, ∃ j r, i ≤ j ∧ j ≤ r ∧ r+3 ≤ cap i D ∧ g j r)
    (i n : Nat) :
    ∃ u : Nat, ∃ xs : List Nat, i ≤ u ∧ u+2 ≤ cap i (D*n) ∧ xs.Nodup ∧ xs.length = n ∧
      ∀ j ∈ xs, i ≤ j ∧ j < u ∧ ∃ r, r < u ∧ g j r := by
  induction n with
  | zero => exact ⟨i, [], Nat.le_refl _, by simp [cap], by simp, rfl, by simp⟩
  | succ n ih =>
    obtain ⟨u, xs, hiu, hu, hn, hl, hx⟩ := ih
    obtain ⟨a,s,hua,has,hcap,ha⟩ := one u
    have hnew : a ∉ xs := by
      intro he
      have := hx a he
      omega
    refine ⟨s+1, a::xs, by omega, ?_, List.nodup_cons.mpr ⟨hnew, hn⟩, by simp [hl], ?_⟩
    · rw [Nat.mul_succ, compose]
      exact Nat.le_trans hcap (Nat.pow_le_pow_left hu _)
    · intro j hj
      rcases List.mem_cons.mp hj with h | h
      · subst j
        exact ⟨by omega, by omega, s, by omega, ha⟩
      · obtain ⟨hij,hju,r,hru,hgr⟩ := hx j h
        exact ⟨hij, by omega, r, by omega, hgr⟩

def Enough (g : Grant) (e : Nat → Nat) (i m : Nat) : Prop :=
  ∃ xs : List Nat, xs.Nodup ∧ e m < xs.length ∧
    ∀ j ∈ xs, i ≤ j ∧ j+2 ≤ cap i m ∧ g j (cap i m)

def LocalErrors (g : Grant) (e : Nat → Nat) (ok : Nat → Prop) : Prop :=
  ∀ (i m : Nat) (xs : List Nat), xs.Nodup →
    (∀ j ∈ xs, i ≤ j ∧ j+2 ≤ cap i m ∧ (∃ r, g j r) ∧ ¬ok j) → xs.length ≤ e m

theorem safe {g : Grant} {e : Nat → Nat} {ok : Nat → Prop} {i m : Nat}
    (down : ∀ {x y : Nat}, x ≤ y → ok y → ok x) (herr : LocalErrors g e ok)
    (h : Enough g e i m) : ok i := by
  obtain ⟨xs, hn, hl, hx⟩ := h
  apply Classical.byContradiction
  intro hi
  apply Nat.not_le_of_lt hl
  apply herr i m xs hn
  intro j hj
  obtain ⟨hij,hcap,hg⟩ := hx j hj
  exact ⟨hij, hcap, ⟨_, hg⟩, fun hok => hi (down hij hok)⟩

theorem fixed_window {g : Grant} {e : Nat → Nat}
    (persists : ∀ j r s, r ≤ s → g j r → g j s) (hg : Timely g)
    (small : ∀ D : Nat, 0 < D → ∃ m, D * (e m + 1) ≤ m) :
    ∃ m, ∀ i, Enough g e i m := by
  obtain ⟨D,hD,one⟩ := absorb hg
  obtain ⟨m,hm⟩ := small D hD
  refine ⟨m, fun i => ?_⟩
  obtain ⟨u,xs,_,hu,hn,hlen,hx⟩ := accumulate one i (e m + 1)
  have hcap : u+2 ≤ cap i m := Nat.le_trans hu (cap_order.mpr hm)
  refine ⟨xs,hn,by omega,?_⟩
  intro j hj
  obtain ⟨hij,hju,r,hru,hgr⟩ := hx j hj
  exact ⟨hij, by omega, persists j r _ (by omega) hgr⟩

/-- Exact integer alternative. It does not need a monotone allowance. -/
theorem alternative (e : Nat → Nat) (he : ∀ m, 0 < e m) :
    (∀ D : Nat, 0 < D → ∃ m, D * (e m + 1) ≤ m) ∨
    (∃ R : Nat, 0 < R ∧ ∀ m, m < R * e m) := by
  by_cases h : ∀ D : Nat, 0 < D → ∃ m, D * (e m + 1) ≤ m
  · exact Or.inl h
  obtain ⟨D, hd⟩ := Classical.not_forall.mp h
  have dpos : 0 < D := Nat.pos_of_ne_zero (by
    intro hzero
    exact hd (fun _ => ⟨0, by simp [hzero]⟩))
  refine Or.inr ⟨2*D, by omega, fun m => ?_⟩
  have hm : m < D * (e m + 1) := Nat.lt_of_not_le (fun hh => hd (fun _ => ⟨m, hh⟩))
  have hmul : D * (e m + 1) ≤ D * (2 * e m) :=
    Nat.mul_le_mul_left D (by have := he m; omega)
  rw [← Nat.mul_assoc, Nat.mul_comm D 2] at hmul
  exact Nat.lt_of_lt_of_le hm hmul

/-- An approval is possible at position j when j+2 is 2^(2^(R*n)). -/
def slot (R n : Nat) := cap 0 (R*n) - 2

theorem slot_eq (R n : Nat) : slot R n + 2 = cap 0 (R*n) := by
  have hh : cap 0 0 ≤ cap 0 (R*n) := cap_order.mpr (Nat.zero_le _)
  exact Nat.sub_add_cancel (by simpa [cap] using hh)

theorem slot_step (R n : Nat) :
    slot R (n+1) + 2 = cap (slot R n) R := by
  rw [slot_eq, Nat.mul_succ, compose]
  change _ = (slot R n + 2) ^ (2^R)
  rw [slot_eq]

/-- A window hitting schedule indices a through a+n spends at least R*n levels. -/
theorem span {R a n i m : Nat} (lo : i ≤ slot R a)
    (hi : slot R (a+n) + 2 ≤ cap i m) : R*n ≤ m := by
  have h := Nat.le_trans hi
    (Nat.pow_le_pow_left (Nat.add_le_add_right lo 2) (2^m))
  rw [slot_eq, slot_eq, ← compose, Nat.mul_add] at h
  exact Nat.le_of_add_le_add_left (cap_order.mp h)

theorem sparse_bound {R a n i m : Nat} {e : Nat → Nat} (allow : ∀ m, m < R * e m)
    (lo : i ≤ slot R a) (hi : slot R (a+n) + 2 ≤ cap i m) :
    n + 1 ≤ e m := by
  have h := span lo hi
  apply Nat.le_of_not_lt
  intro ho
  have he : R * e m ≤ R * n := Nat.mul_le_mul_left R (by omega)
  have := allow m
  omega

#print axioms safe
#print axioms fixed_window
#print axioms alternative
#print axioms slot_step
#print axioms sparse_bound
end ApprovalWindows
