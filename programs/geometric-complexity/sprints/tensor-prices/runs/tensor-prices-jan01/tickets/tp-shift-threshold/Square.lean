import Packing

/- The intermediate square price in prices.md. -/
namespace Pack
noncomputable section

variable {I J : Type} {n m a s u p : ℕ} {M N L S : I → J → ℝ}

def box (M N : I → J → ℝ) (x : I × I) (y : J × J) : ℝ := M x.1 y.1 * N x.2 y.2
def shift (L : I → J → ℝ) (e : ℝ) (x : I) (y : J) : ℝ := L x y - e

theorem Width.boxed (h : Width M n) (g : Width N m) : Width (box M N) (n*m) := by
  obtain ⟨T, ht, et, r, v, hr, hv, he⟩ := h
  obtain ⟨U, hu, eu, q, w, hq, hw, hf⟩ := g
  refine ⟨T × U, inferInstance, by rw [Fintype.card_prod, et, eu],
    fun t x => r t.1 x.1 * q t.2 x.2, fun t y => v t.1 y.1 * w t.2 y.2,
    fun t x => mul_nonneg (hr _ _) (hq _ _), fun t y => mul_nonneg (hv _ _) (hw _ _), ?_⟩
  intro x y
  dsimp only [box]
  rw [he, hf, Fintype.sum_prod_type, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro t _
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem Width.ones : Width (fun (_ : I) (_ : J) => (1:ℝ)) 1 :=
  ⟨Unit, inferInstance, Fintype.card_unit, fun _ _ => 1, fun _ _ => 1,
    by simp, by simp, by simp⟩

theorem positiveShift {d C : ℝ} (hd : 0 < d) (hle : d ≤ 1) (hc : 1 ≤ C) :
    0 < d^2/(2*C) ∧ d^2/(2*C) ≤ 1 := by
  have h : 0 < 2*C := by linarith
  exact ⟨div_pos (by positivity) h, (div_le_iff₀ h).mpr (by nlinarith)⟩

/-- All prices in the sum count actual individual labels. -/
theorem guarded {d C : ℝ} (hd : 0 < d) (hc : 0 < C) (l : Width L n)
    (b : Width S s) (h : Width (fun x y => L x y - S x y) a)
    (g : Width (shift S d) u) (t : Width (fun x y => C - L x y) p) :
    Width (box (shift L (d^2/(2*C))) (shift L (d^2/(2*C))))
      (2*a*n + 2*s*(a+u) + 2*(u+p) + 1) := by
  have r : Width (shift L d) (a+u) := by
    convert h.add g using 1
    funext x y
    unfold shift
    ring
  have w : Width (fun x y => S x y - d/C * L x y) (u+p) := by
    convert g.add (t.scale (show 0 ≤ d/C by positivity)) using 1
    funext x y
    unfold shift
    field_simp
    ring
  have one := Width.ones (I := I) (J := J)
  have f := ((((h.boxed l).add (l.boxed h)).add ((b.boxed r).add (r.boxed b))).scale
    (show 0 ≤ (1:ℝ)/2 by norm_num)).add (((w.boxed one).add (one.boxed w)).scale
    (show 0 ≤ d/2 by positivity))
  have f' := f.add ((Width.ones (I := I × I) (J := J × J)).scale (sq_nonneg (d^2/(2*C))))
  convert f' using 1
  · funext x y
    dsimp only [box, shift]
    field_simp
    ring
  · ring

#print axioms Pack.guarded
#print axioms Pack.positiveShift

end
end Pack
