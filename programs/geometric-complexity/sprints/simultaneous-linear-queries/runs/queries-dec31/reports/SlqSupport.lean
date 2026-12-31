import SlqColumns

/- Support is specified on all real linear objectives. The dual of a
   coordinate space is used so that price pullback is composition. -/
namespace SlqSupport
open SlqGates SlqExposure SlqStep SlqQuery SlqCheck Finset Filter
noncomputable section

abbrev Price (E : Type) [AddCommGroup E] [Module ℝ E] := E →ₗ[ℝ] ℝ

variable {E U : Type} [AddCommGroup E] [Module ℝ E] [AddCommGroup U] [Module ℝ U]
  {W A B : Type} {n u r : ℕ}

def back (P : E →ₗ[ℝ] U) : Price U →ₗ[ℝ] Price E where
  toFun p := p.comp P
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

def Exact (v : W → E) (f : Price E → ℝ) :=
  ∀ p, (∀ w, p (v w) ≤ f p) ∧ ∃ w, f p = p (v w)

def Uniform (v : W → E) (f : Price E → ℝ) :=
  ∃ (h : Price E → ℝ) (M : ℝ), Exact v h ∧ ∀ p, |f p - h p| ≤ M

theorem Exact.uniform {v : W → E} {f : Price E → ℝ} (h : Exact v f) : Uniform v f :=
  ⟨f,0,h,fun p => by simp⟩

theorem Exact.scale {v : W → E} {f : Price E → ℝ} (h : Exact v f)
    (p : Price E) {t : ℝ} (ht : 0 ≤ t) : f (t • p) = t * f p := by
  obtain ⟨hp,w,hw⟩ := h p
  obtain ⟨hq,y,hy⟩ := h (t • p)
  apply le_antisymm
  · rw [hy]
    exact mul_le_mul_of_nonneg_left (hp y) ht
  · rw [hw]
    exact hq w

theorem Exact.change {v : W → E} {f : Price E → ℝ} (h : Exact v f)
    (P : E →ₗ[ℝ] U) : Exact (fun w => P (v w)) (fun p => f (back P p)) :=
  fun p => h (back P p)

/-- A finite error on the whole price space disappears from the slope.
    The constant need not be known to the program. -/
theorem removeError {v : W → E} {f : Price E → ℝ} (p : Graph (Price E) n f)
    (h : Uniform v f) : ∃ F, Hinges (Price E) n F ∧ Exact v F := by
  obtain ⟨g,M,exactG,err⟩ := h
  obtain ⟨F,hF,ray⟩ := p.slope
  have eq : F = g := by
    funext x
    obtain ⟨c,hc⟩ := ray x 0
    have bounded : ∀ᶠ t : ℝ in atTop, |t * F x + c - t * g x| ≤ M := by
      filter_upwards [hc, eventually_ge_atTop (0:ℝ)] with t ht hp
      rw [add_zero] at ht
      simpa only [ht,exactG.scale x hp] using err (t • x)
    rcases lt_trichotomy (F x) (g x) with hl|he|hg
    · obtain ⟨t,hb,ht⟩ := (bounded.and (dominates hl (c+M) 0)).exists
      linarith [(abs_le.mp hb).1]
    · exact he
    · obtain ⟨t,hb,ht⟩ := (bounded.and (dominates hg M c)).exists
      linarith [(abs_le.mp hb).2]
  exact ⟨F,hF,eq.symm ▸ exactG⟩

def Cost (A : Type) (n : ℕ) :=
  ∃ f, Hinges (Price (Point A)) n f ∧ Exact ver f

theorem relabel (e : B ≃ A) (h : Cost A n) : Cost B n := by
  obtain ⟨f,p,ex⟩ := h
  refine ⟨_,p.pre (back (pull e)),fun v => ?_⟩
  obtain ⟨le,w,hw⟩ := ex (back (pull e) v)
  refine ⟨fun y => ?_,w ∘ e, hw⟩
  have he : pull e (ver (y ∘ e.symm)) = ver y := by
    funext i j
    simp [pull,ver]
  have hy : v (pull e (ver (y ∘ e.symm))) ≤ _ := le (y ∘ e.symm)
  rwa [he] at hy

def extract (r : ℕ) (A : Type) : Price (Point (Parent u r A)) →ₗ[ℝ] Square u where
  toFun p i j := p (rectangle r A i j)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem kills {f : Price (Point (Parent u r A)) → ℝ} (h : Exact ver f)
    (p : Price (Point (Parent u r A))) (line : f p + f (-p) = 0) :
    extract r A p = 0 := by
  have one (w) : p (ver w) = f p := by
    have neg : -p (ver w) ≤ f (-p) := (h (-p)).1 w
    linarith [(h p).1 w]
  funext i j
  change p (rectangle r A i j) = 0
  simp [rectangle, map_add, map_sub, one]

/-- At t+1 a maximizing word has zero base loss. Otherwise this same
    word at t beats the constant tangent value. -/
theorem smaller (hu : 0 < u) (a : Request u) {z : Vec u} (hz : legal z)
    {f D : Price (Point (Parent u (reg u) A)) → ℝ}
    (h : Exact ver f) (d : Tangent f (score a z) D) :
    Exact (ver (A := Bank u A)) (fun p => D (back (pull keep) p)) := by
  let s := score (A := A) (r := reg u) a z
  have hs : f s = 0 := by
    obtain ⟨le,w,hw⟩ := h s
    obtain ⟨v,hv,_⟩ := extendWord hu a (fun _ : Bank u A => false)
    have hzv : s (ver v) = 0 := (winners a hz v).2.mpr hv
    exact le_antisymm (hw.trans_le (winners a hz w).1) (hzv.symm.trans_le (le v))
  intro p
  let v := back (pull (keep (u := u) (r := reg u) (A := A))) p
  obtain ⟨t,ht⟩ := eventually_atTop.mp (d v)
  have eq (b : ℝ) (hb : t ≤ b) : f (b • s + v) = D v := by
    have e : f (b • s + v) = b * f s + D v := ht b hb
    rwa [hs,mul_zero,zero_add] at e
  constructor
  · intro w
    obtain ⟨y,hy,ey⟩ := extendWord hu a w
    have hzero : s (ver y) = 0 := (winners a hz y).2.mpr hy
    have he : v (ver y) = p (ver w) := congrArg p ey
    have hit := (h (t • s + v)).1 y
    rw [LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul, hzero, mul_zero,
      zero_add, he, eq t le_rfl] at hit
    exact hit
  · obtain ⟨y,hy⟩ := (h ((t+1) • s + v)).2
    have le := (h (t • s + v)).1 y
    rw [eq _ (by linarith), LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul] at hy
    rw [eq _ le_rfl, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul] at le
    have hneg : s (ver y) ≤ 0 := (winners a hz y).1
    have he : D v = v (ver y) := by
      have ez : s (ver y) = 0 := by linarith
      rwa [ez, mul_zero, zero_add] at hy
    exact ⟨y ∘ keep,he⟩

theorem drop (hu : 0 < u) (h : Cost (Parent u (reg u) A) n) (cap : 2*n ≤ u^3) :
    ∃ m, Cost (Bank u A) m ∧ m + T u ≤ n := by
  classical
  obtain ⟨f,hf,ex⟩ := h
  obtain ⟨K,straight,price⟩ := SlqColumns.dictionary hf (Square u)
  obtain ⟨D,hd,pay⟩ := price (extract (reg u) A) (fun p hp => kills ex p (straight p hp))
  have dc : Fintype.card D ≤ u^3 := by
    rw [Fintype.card_coe]
    exact hd.trans cap
  obtain ⟨a,z,hz,hit⟩ := force hu (fun i : D => i.val) dc
  obtain ⟨S,m,F,sub,hs,bill,prog,ray⟩ := pay (score a z)
  have eq : extract (reg u) A (score a z) = outer a z := by
    funext i j
    exact mixed a z i j
  rw [eq] at hs
  let P := fun x => x ∈ D
  have goes : (S : Set (Square u)) ⊆ (fun i : D => i.val) '' (↑(S.subtype P) : Set D) := by
    intro x hx
    refine ⟨⟨x,sub hx⟩,?_,rfl⟩
    exact mem_subtype.mpr hx
  have charge := hit (S.subtype P) (Submodule.span_mono goes hs)
  rw [card_subtype] at charge
  have bound := charge.trans (card_filter_le S P)
  refine ⟨m,⟨_,prog.pre (back (pull keep)),smaller hu a hz ex ray⟩,by omega⟩

theorem iterate [Fintype A] (hu : 0 < u) (k : ℕ)
    (space : 2*u + k*reg u ≤ Fintype.card A) (h : Cost A n) (cap : 2*n ≤ u^3) :
    k * T u ≤ n := by
  induction k generalizing A n with
  | zero => simp
  | succ k ih =>
    let t := Fintype.card A - (2*u + reg u)
    let X := Parent u (reg u) (Fin t)
    rw [Nat.succ_mul k] at space
    have hx : Fintype.card X = Fintype.card A := by
      simp only [X, Parent, Bank, Fintype.card_sum, Fintype.card_fin, t]
      omega
    obtain ⟨m,child,dec⟩ := drop hu (relabel (Fintype.equivOfCardEq hx) h) cap
    have hf : 2*u + k*reg u ≤ Fintype.card (Bank u (Fin t)) := by
      simp only [Bank, Fintype.card_sum, Fintype.card_fin, t]
      omega
    have lower := ih hf child (by omega)
    rw [Nat.succ_mul]
    omega

theorem charge [Fintype A] (h : Cost A n) (size : u = Fintype.card A / 5)
    (hu : 128 ≤ u) : steps (Fintype.card A) u * T u ≤ n := by
  obtain ⟨hs,hf⟩ := SlqStep.fit size hu
  by_cases cap : 2*n ≤ u^3
  · exact iterate (by omega) _ hf h cap
  · have ht : T u ≤ u^2 := (attained u).2 (fallback u)
    have le := Nat.mul_le_mul hs ht
    rw [mul_assoc, show u*u^2 = u^3 by ring] at le
    omega

#print axioms removeError
#print axioms kills
#print axioms smaller
#print axioms drop
#print axioms iterate
#print axioms charge
end
end SlqSupport
