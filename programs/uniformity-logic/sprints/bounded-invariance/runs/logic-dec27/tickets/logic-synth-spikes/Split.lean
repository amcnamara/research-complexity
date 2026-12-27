import Std

/- One decision in the high-length search. A and the two types
   include all old restrictions. A cheap certificate is a transcript
   on the left after fixing the right coordinates. -/
namespace Split

theorem halve {X Y : Type} (A : X → Y → Prop)
    (L : X → Prop) (R : Y → Prop) (query : X → Y → Prop)
    (cheap : (X → Prop) → Prop)
    (base : ∃ x y, A x y ∧ L x ∧ R y)
    (path : ∀ x y, A x y → query x y →
      ∃ keep : X → Prop, cheap keep ∧ keep x ∧
        ∀ x', A x' y → keep x' → query x' y) :
    (∃ y, ∃ keep : X → Prop, cheap keep ∧
      (∃ x, A x y ∧ keep x ∧ L x) ∧
      ∀ x, A x y → keep x → query x y) ∨
    (∃ x, L x ∧ (∃ y, A x y ∧ R y) ∧
      ∀ y, A x y → ¬ query x y) := by
  by_cases hit : ∃ x y, A x y ∧ L x ∧ query x y
  · obtain ⟨x, y, ha, hl, hq⟩ := hit
    obtain ⟨keep, hc, hk, force⟩ := path x y ha hq
    exact Or.inl ⟨y, keep, hc, ⟨x, ha, hk, hl⟩, force⟩
  · obtain ⟨x, y, ha, hl, hr⟩ := base
    exact Or.inr ⟨x, hl, ⟨y, ha, hr⟩, fun v hv hq => hit ⟨x, v, hv, hl, hq⟩⟩

/- A state consists of an active interval with base, frozen outside,
   reservations and valid old decisions. Its fuel is log2 of its length.
   A threshold is the zero-based first success with the end sentinel.
   Only prefix questions about this threshold are used. -/
structure Game (S W : Type) where
  live : S → W → Prop
  fuel : S → Nat
  inhabited : ∀ s, ∃ w, live s w

variable {S W : Type} (G : Game S W)

def canSplit (f : W → Nat) :=
  ∀ s, 0 < G.fuel s → ∀ m : Nat,
    ∃ t, G.fuel s ≤ G.fuel t + 1 ∧ (∀ w, G.live t w → G.live s w) ∧
      ((∀ w, G.live t w → f w < m) ∨ (∀ w, G.live t w → m ≤ f w))

theorem locate (f : W → Nat) (cut : canSplit G f) (b : Nat) :
    ∀ (s : S) (l : Nat), b ≤ G.fuel s →
    (∀ w, G.live s w → l ≤ f w ∧ f w < l + 2^b) →
    ∃ t, G.fuel s ≤ G.fuel t + b ∧ (∀ w, G.live t w → G.live s w) ∧
      (∃ n, ∀ w, G.live t w → f w = n) := by
  induction b with
  | zero =>
    intro s l _ h
    refine ⟨s, by omega, fun _ h' => h', l, ?_⟩
    intro w hw
    have h' := h w hw
    simp only [Nat.pow_zero] at h'
    omega
  | succ b ih =>
    intro s l hs h
    obtain ⟨t, ht, sub, side⟩ := cut s (by omega) (l + 2^b)
    have half : ∃ l', ∀ w, G.live t w → l' ≤ f w ∧ f w < l' + 2^b := by
      rcases side with left | right
      · exact ⟨l, fun w hw => ⟨(h w (sub w hw)).1, left w hw⟩⟩
      · refine ⟨l + 2^b, ?_⟩
        intro w hw
        have hi := (h w (sub w hw)).2
        rw [Nat.pow_succ] at hi
        exact ⟨right w hw, by omega⟩
    obtain ⟨l', h'⟩ := half
    obtain ⟨u, hu, sub', fixed⟩ := ih t l' (by omega) h'
    exact ⟨u, by omega, fun w hw => sub w (sub' w hw), fixed⟩

theorem allFixed (b : Nat) (fs : List (W → Nat))
    (legal : ∀ f ∈ fs, canSplit G f ∧ ∀ w, f w < 2^b)
    (s : S) (enough : fs.length * b ≤ G.fuel s) :
    ∃ t, G.fuel s ≤ G.fuel t + fs.length * b ∧ (∀ w, G.live t w → G.live s w) ∧
      ∃ w, G.live t w ∧ ∀ f ∈ fs, ∀ v, G.live t v → f v = f w := by
  induction fs generalizing s with
  | nil =>
    obtain ⟨w, hw⟩ := G.inhabited s
    exact ⟨s, by simp, fun _ h => h, w, hw, by simp⟩
  | cons f fs ih =>
    rw [List.length_cons, Nat.succ_mul] at enough ⊢
    obtain ⟨cut, rng⟩ := legal f (by simp)
    obtain ⟨t, ht, sub, n, pin⟩ := locate G f cut b s 0 (by omega)
      (fun w _ => ⟨Nat.zero_le _, by simpa using rng w⟩)
    obtain ⟨u, hu, sub', w, hw, rest⟩ :=
      ih (fun g hg => legal g (List.mem_cons_of_mem _ hg)) t (by omega)
    refine ⟨u, by omega, fun v hv => sub v (sub' v hv), w, hw, ?_⟩
    intro g hg v hv
    rcases List.mem_cons.mp hg with rfl | tail
    · exact (pin v (sub' v hv)).trans (pin w (sub' w hw)).symm
    · exact rest g tail v hv

#print axioms halve
#print axioms locate
#print axioms allFixed
end Split
